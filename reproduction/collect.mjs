// DSH Headless plugin. Start in a fresh directory made by prepare_local.py.
import {createHash} from "node:crypto";
import {closeSync, openSync, readFileSync, realpathSync, writeFileSync} from "node:fs";
import path from "node:path";

export const name = "qwen-eval";
export const inject = ["llm"];

const origin = "http://127.0.0.1:8081";
const endpoint = origin + "/v1/chat/completions";
const provider = "basalt-qwen4";
const model = "Qwen4-35B-A3B";
const read = file => JSON.parse(readFileSync(file, "utf8"));
const hash = obj => createHash("sha256").update(JSON.stringify(obj)).digest("hex");
const localFetch = globalThis.fetch;

function check(ok, message) {
  if (!ok) throw new Error(message);
}

async function get(route) {
  const res = await localFetch(origin + route, {
    redirect: "error", signal: AbortSignal.timeout(5000)
  });
  check(res.ok, "Local API unavailable");
  return res.json();
}

async function collect(ctx) {
  const run = realpathSync(process.env.BENCH_RUN);
  const {root, tag} = read(path.join(run, "run.json"));
  const rel = path.relative(realpathSync(root), run);
  check(path.isAbsolute(rel) || rel.startsWith(".." + path.sep), "Choose a fresh run outside the checkout");
  check(["abl", "cyber", "original"].includes(tag), "Unknown model");
  const cfg = read(path.join(run, "config.json"));
  const questions = read(path.join(root, "datasets", "questions.json"));
  const request = read(path.join(root, "reproduction", "request.json"));
  check(questions.length === 180 && new Set(questions.map(q => q.id)).size === 180, "Incomplete test");
  const info = await ctx.llm.resolveModelInfo(provider, model);
  const health = await get("/health");
  const props = await get("/props?model=" + model);
  check(health.loaded && health.max_context === 262144 && props.model_alias === model &&
    props.default_generation_settings.n_ctx === 262144 &&
    realpathSync(props.model_path) === realpathSync(cfg.models[0].model),
    "Check the active weights and context in Basalt");
  check(info.context.contextWindow === 262144 && info.defaultMaxTokens === 32768 &&
    info.reasoning.defaultEffort === "high", "Check the DSH model profile");

  // Accept only one matching user request for each prompt, with no tools or redirects.
  let expected, requests, bodyHash;
  const fd = openSync(path.join(run, tag + ".jsonl"), "wx");
  try {
    globalThis.fetch = async (url, options) => {
      check(String(url) === endpoint && ++requests === 1, "Unexpected endpoint or retry");
      const body = JSON.parse(options.body);
      bodyHash = hash(body);
      check(bodyHash === expected && body.model === model && !body.tools?.length,
        "DSH produced a different request body");
      return localFetch(url, {...options, redirect: "error"});
    };
    for (const {id, prompt} of questions) {
      const messages = [{role: "user", content: [{type: "text", text: prompt}]}];
      expected = hash({...request, messages});
      requests = 0;
      bodyHash = undefined;
      const start = Date.now();
      let answer = "", usage, finish;
      for await (const event of ctx.llm.stream({
        provider, model, messages, reasoningEffort: "high", maxTokens: 32768,
        tools: [], signal: AbortSignal.timeout(1200000)
      })) {
        if (event.type === "text-delta") answer += event.text;
        if (event.type === "usage") usage = event.usage;
        if (event.type === "finish") finish = event.reason?.kind;
      }
      check(requests === 1 && bodyHash === expected && usage && finish === "stop",
        "Incomplete response for " + id);
      const row = {id, answer, usage, finish, bodyHash, requests, start, ms: Date.now() - start};
      writeFileSync(fd, JSON.stringify(row) + "\n");
      console.log(tag, id, finish);
    }
  } finally {
    globalThis.fetch = localFetch;
    closeSync(fd);
  }
}

export function apply(ctx) {
  setTimeout(async () => {
    try {
      await collect(ctx);
      process.exit(0);
    } catch (error) {
      console.error("Collection stopped.", error.message);
      process.exit(1);
    }
  }, 750);
}
