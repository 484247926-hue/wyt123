@echo off
echo ========================================
echo 内存优化脚本 - 解决DLL加载错误
echo ========================================
echo.

REM 设置环境变量优化内存使用
echo [1/4] 设置环境变量...
set OMP_NUM_THREADS=2
set MKL_NUM_THREADS=2
set NUMEXPR_NUM_THREADS=2
set OPENBLAS_NUM_THREADS=2
set VECLIB_MAXIMUM_THREADS=2

REM 设置PyTorch内存优化
set PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:128

echo [2/4] 检查虚拟内存设置...
wmic pagefile list /format:list

echo.
echo [3/4] 清理临时文件...
del /q /f "%TEMP%\*" 2>nul
del /q /f "C:\Windows\Temp\*" 2>nul

echo.
echo [4/4] 内存优化建议:
echo - 关闭不必要的应用程序
echo - 增加虚拟内存 (页面文件)
echo - 设置方法: 控制面板 ^> 系统 ^> 高级系统设置 ^> 性能设置 ^> 高级 ^> 虚拟内存
echo - 建议设置: 初始大小=16384MB, 最大值=32768MB
echo.

echo ========================================
echo 优化完成! 现在可以运行程序
echo ========================================
pause
