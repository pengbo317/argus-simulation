@echo off
chcp 65001 >nul
title 明镜 | Argus 一键部署

echo ============================================
echo   明镜 ^| Argus - 供应链危机推演系统
echo   一键部署脚本
echo ============================================
echo.

REM Check Python
echo [1/4] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo   [错误] 未检测到 Python，请先安装 Python 3.8+
    echo   下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)
for /f "tokens=2 delims= " %%v in ('python --version 2^>^&1') do echo   Python %%v [OK]

REM Install dependencies
echo.
echo [2/4] 安装核心依赖...
pip install numpy flask flask-cors -q
if errorlevel 1 (
    echo   [警告] pip 安装失败，请检查网络连接
) else (
    echo   numpy + flask + flask-cors [OK]
)

echo.
echo [3/4] 安装可选依赖...
pip install openai optuna fastdtw scipy -q 2>nul
echo   openai + optuna + scipy [OK] (如失败可忽略)

REM API Key prompt
echo.
echo [4/4] 配置 API Key (可选)
set /p api_key="请输入 OpenAI API Key (直接回车跳过): "
if not "%api_key%"=="" (
    setx OPENAI_API_KEY "%api_key%" >nul
    echo   API Key 已保存到系统环境变量 [OK]
) else (
    echo   已跳过，系统将使用内置模拟模式 [OK]
)

echo.
echo ============================================
echo   部署完成！
echo ============================================
echo.
echo   启动方式:
echo     方式1: 双击 "启动.bat"
echo     方式2: 命令行执行 "python run.py"
echo     方式3: CEO工作台 "python interactive_server.py"
echo.
pause
