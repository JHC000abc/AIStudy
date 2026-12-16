卷就完了!!!


## 依赖环境

### 宿主机系统
```bash
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
VERSION="24.04.5 LTS (Noble Numbat)"
VERSION_CODENAME=noble
ID=ubuntu
ID_LIKE=debian
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
UBUNTU_CODENAME=noble
LOGO=ubuntu-logo
```


### docker运行环境系统
```bash
NAME="Ubuntu"
VERSION="20.04.6 LTS (Focal Fossa)"
ID=ubuntu
ID_LIKE=debian
PRETTY_NAME="Ubuntu 20.04.6 LTS"
VERSION_ID="20.04"
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
VERSION_CODENAME=focal
UBUNTU_CODENAME=focal
```

### 显卡
```bash
nvcc: NVIDIA (R) Cuda compiler driver
Copyright (c) 2005-2023 NVIDIA Corporation
Built on Fri_Jan__6_16:45:21_PST_2023
Cuda compilation tools, release 12.0, V12.0.140
Build cuda_12.0.r12.0/compiler.32267302_0
```

```bash
NVIDIA-SMI version  : 550.163.01
NVML version        : 550.163
DRIVER version      : 550.163.01
CUDA Version        : 12.4
```


### 宿主机 ollama(适配1050显卡, 国内目前可用华为云镜像加速)
```bash
docker run -d \
  --name ollama \
  --restart always\
  --gpus all \
  -v ollama:/root/.ollama \
  -v /home/jhc/shared/ollama:/usr/share/ollama/.ollama/models \
  -p 11434:11434 \
  -e OLLAMA_HOST=0.0.0.0:11434 \
  -e OLLAMA_KEEP_ALIVE=-1 \
  ollama/ollama:0.17.4
```

### traceagent-server
```bash
docker run -itd --name traceagent-server -p 6832:6832 -v /home/jhc/shared/traceagent/data:/data --restart=always ashishchaudhary008/traceagent-server
```

