# Pytest API 自动化测试框架

基于 pytest 的接口自动化测试框架，支持数据驱动、关键字驱动和多环境切换。

## 项目结构

```
pytest-api-framework/
├── api_keys/              # API 请求封装
├── conf/                  # 配置文件
├── test_cases/           # 测试用例
├── test_data/            # 测试数据
└── demo/                 # 示例代码
```

## 快速开始

### 1. 创建 conda 环境

```bash
conda env create -f environment.yml
conda activate pytest-api-framework
```

### 2. 配置环境

复制配置文件模板：
```bash
cp conf/server.ini.example conf/server.ini
```

编辑 `conf/server.ini`，配置你的测试服务器地址和认证信息。

### 3. 运行测试

```bash
# 执行所有测试
pytest test_cases/ -v

# 执行特定文件
pytest test_cases/test_blackcore.py -v

# 生成 allure 报告
pytest test_cases/ --alluredir=./allure-results
allure serve ./allure-results
```

## 依赖包

- pytest - 测试框架
- allure-pytest - 测试报告
- requests - HTTP 请求
- pyyaml - YAML 数据读取
- jsonpath - 数据提取

## 注意事项

⚠️ **不要将 `conf/server.ini` 上传到 git**，它包含敏感信息！

配置文件已在 `.gitignore` 中被忽略。
