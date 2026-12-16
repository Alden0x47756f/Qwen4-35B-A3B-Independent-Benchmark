# Qwen4-35B-A3B NVFP4 本地部署整合包

**系统要求**　Windows x64、NVIDIA Blackwell 显卡（计算能力 12.0）和 R580 或更新版本的驱动。整合包不含显卡驱动和模型权重。

用 Basalt 在 Windows x64 本地运行 Qwen4-35B-A3B NVFP4，再用 DeepSeek Harness（DSH）对话。本版包含 Basalt 0.7.1、DSH 0.2.2-rc.5、离线运行环境安装脚本，以及 DSH 上下文同步工具。

## 下载与使用

1. 打开 [整合包下载页](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/releases/tag/deployment-v1.0.0)，下载附件中的 `Qwen4-35B-A3B-NVFP4_Windows-x64_offline.zip`。将 ZIP 解压到目标电脑准备长期使用的位置。
2. 单独下载 [NVFP4 模型权重](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/blob/main/Qwen4-35B-A3B-NVFP4.basalt)，将文件放在解压目录的 `Weight\Qwen4-35B-A3B-NVFP4.basalt`。
3. 双击 `Scripts\离线安装环境.bat`，安装完成后双击 `Scripts\检测Basalt环境.bat`。
4. 安装包根目录的 DSH 桌面程序。双击 `basalt\启动模型服务.bat`，服务就绪后双击 `Scripts\align.bat`。重新打开 DSH，在新会话中选择 `qwen4-35b-a3b`。

完整的首次使用流程、日常启停和上下文调整见[整合包使用说明](整合包使用说明.md)或 [PDF 版](整合包使用说明.pdf)。[Basalt 0.7.1 系统要求](https://github.com/jesdga95/basalt/blob/v0.7.1/docs/platforms.md)

## 模型参数

1. 默认配置适用于 **RTX 5070 Ti 或 RTX 5080 搭配 32 GB 内存**。如果显存和内存充足，可在[配置文件](basalt/config/qwen4-35b-a3b_config.json)中调整上下文长度等参数。

2. 如果你的设备接近 **RTX 5060（8 GB 显存）和 32 GB 内存**，可在启动前将 [RTX 5060 配置文件](presets/RTX5060-8GB-32GB/qwen4-35b-a3b_config.json) 复制到 `basalt\config\` 并覆盖同名文件，再启动模型服务并运行 `Scripts\align.bat` 同步 DSH 上下文。

## 许可证

部署脚本、配置和整合包使用说明采用 [MIT 许可证](LICENSE)。随包软件、运行库和安装程序使用各自的许可证，详见[第三方组件说明](THIRD_PARTY_NOTICES.md)。
