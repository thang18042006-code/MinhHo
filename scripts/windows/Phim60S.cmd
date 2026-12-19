@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
set "SCRIPT=/opt/phim60s/source/scripts/windows/run.sh"
:menu
echo.
echo PHIM 60S    YouTube @60giayss
echo 1. Cài bộ dựng và AI trong Ubuntu 24.04
echo 2. Kết nối YouTube trên máy này
echo 3. Kiểm tra kênh và dựng thử, KHÔNG đăng
echo 4. Bật lịch sau khi đã tắt lịch YouTube cũ
echo 5. Tình trạng và nhật ký
echo 6. Khóa đăng và tắt lịch trên máy này
echo 7. Xem các tệp đã dựng
echo 8. Nhập DuPhong.zip đặt cạnh tệp Phim60S.cmd
echo 0. Thoát
choice /c 123456780 /n /m "Chọn 1-8 hoặc 0: "
if errorlevel 9 exit /b 0
if errorlevel 8 goto importbank
if errorlevel 7 goto files
if errorlevel 6 goto stop
if errorlevel 5 goto status
if errorlevel 4 goto enable
if errorlevel 3 goto preview
if errorlevel 2 goto google
if errorlevel 1 goto setup
goto menu
:setup
wsl.exe -d Ubuntu-24.04 --exec bash ./install.sh
if errorlevel 1 echo Hãy xem lỗi ở trên. Nếu thiếu WSL, đọc HUONG-DAN.txt.
goto menu
:google
start "Ket noi Google - dong sau khi xac minh" wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% connect
timeout /t 4 /nobreak >nul
start "" http://localhost:8766/
echo Khi đã xác minh đúng kênh, đóng cửa sổ kết nối rồi chọn 3.
goto menu
:preview
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% ready
if errorlevel 1 goto menu
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% preview
if errorlevel 1 goto menu
start "" explorer.exe "\\wsl.localhost\Ubuntu-24.04\opt\phim60s\xem-thu"
goto menu
:enable
echo Chỉ tiếp tục sau khi xem bản thử và tắt lịch YouTube trên Codex.
choice /c NK /n /m "N = quay lại, K = đã tắt lịch cũ và muốn đăng công khai: "
if not errorlevel 2 goto menu
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% activate
if errorlevel 1 goto menu
schtasks.exe /Create /SC MINUTE /MO 2 /TN Phim60S-YouTube /TR "wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% tick" /IT /F
if errorlevel 1 goto failed
schtasks.exe /Create /SC MINUTE /MO 2 /TN Phim60S-Producer /TR "wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% producer" /IT /F
if not errorlevel 1 goto menu
schtasks.exe /Delete /TN Phim60S-YouTube /F
:failed
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% stop
goto menu
:status
schtasks.exe /Query /TN Phim60S-YouTube /FO LIST
schtasks.exe /Query /TN Phim60S-Producer /FO LIST
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% status
goto menu
:stop
schtasks.exe /Delete /TN Phim60S-Producer /F
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% stop
schtasks.exe /Delete /TN Phim60S-YouTube /F
goto menu
:files
wsl.exe -d Ubuntu-24.04 --exec true
start "" explorer.exe "\\wsl.localhost\Ubuntu-24.04\opt\phim60s\live\output"
goto menu
:importbank
wsl.exe -d Ubuntu-24.04 --exec bash %SCRIPT% import
goto menu
