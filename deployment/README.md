# Qwen4-35B-A3B NVFP4 本地部署整合包

在 Windows x64 上用 Basalt 运行 Qwen4-35B-A3B，再通过 DeepSeek Harness（DSH）对话。可选择原版或 SC117 消融版，两者都使用 NVFP4 格式。

整合包包含 Basalt 0.7.1、DSH 0.2.2-rc.5、离线环境安装脚本和 DSH 上下文同步工具。**模型权重和显卡驱动需另行下载。**

**系统要求**　Windows x64、NVIDIA Blackwell 显卡（计算能力 12.0）和 R580 或更新版本的驱动。详见 [Basalt 0.7.1 系统要求](https://github.com/jesdga95/basalt/blob/v0.7.1/docs/platforms.md)。

## 下载整合包和模型权重

下载 [Windows x64 离线整合包 ZIP](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/releases/download/deployment-v1.0.0/Qwen4-35B-A3B-NVFP4_Windows-x64_offline.zip) 并完整解压。可在[发布页](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/releases/tag/deployment-v1.0.0)获取 ZIP 的 SHA-256 校验文件。

从下表任选一个完整权重文件，放入解压目录下的 `Weight\` 文件夹。如果没有该文件夹，请先新建。

| 模型 | Hugging Face 直链 | 大小 |
| --- | --- | ---: |
| 原版（jesdga） | [下载 Qwen4-35B-A3B-NVFP4.basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/resolve/main/Qwen4-35B-A3B-NVFP4.basalt?download=true) | 约 34.4 GB |
| 消融版（SC117） | [下载 Qwen4-35B-A3B-abliterated-NVFP4.basalt](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/resolve/main/Qwen4-35B-A3B-abliterated-NVFP4.basalt?download=true) | 约 34.4 GB |

- **使用原版**　保留下载时的文件名，默认配置即可加载。
- **使用消融版**　保留下载时的文件名，打开 [`basalt\config\qwen4-35b-a3b_config.json`](basalt/config/qwen4-35b-a3b_config.json)，将 `model` 的值改为 `../../Weight/Qwen4-35B-A3B-abliterated-NVFP4.basalt`。如果使用下方的 RTX 5060 预设，请先复制预设，再修改路径。

两个文件可以同时保存在 `Weight\` 下。切换模型时，先停止模型服务，将 `model` 路径中的文件名换成要加载的文件名，再重新启动服务。

## 安装与启动

1. 双击 `Scripts\离线安装环境.bat`，安装完成后双击 `Scripts\检测Basalt环境.bat`。
2. 安装整合包根目录下的 DSH 桌面程序，安装后退出 DSH。
3. 双击 `basalt\启动模型服务.bat`，服务就绪后双击 `Scripts\align.bat`。重新打开 DSH，在新会话中选择 `qwen4-35b-a3b`。

完整的首次使用流程、日常启停和上下文调整见[整合包使用说明](整合包使用说明.md)或 [PDF 版](整合包使用说明.pdf)。

## 模型参数

1. 默认配置适用于 **RTX 5070 Ti 或 RTX 5080 搭配 32 GB 内存**。如果显存和内存充足，可在[配置文件](basalt/config/qwen4-35b-a3b_config.json)中调整上下文长度等参数。

2. 如果你的设备接近 **RTX 5060（8 GB 显存）和 32 GB 内存**，可在启动前将 [RTX 5060 配置文件](presets/RTX5060-8GB-32GB/qwen4-35b-a3b_config.json) 复制到 `basalt\config\` 并覆盖同名文件，再启动模型服务并运行 `Scripts\align.bat` 同步 DSH 上下文。

## 许可证

部署脚本、配置和整合包使用说明采用 [MIT 许可证](LICENSE)。随包软件、运行库和安装程序使用各自的许可证，详见[第三方组件说明](THIRD_PARTY_NOTICES.md)。
