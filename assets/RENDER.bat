@echo off
setlocal
cd /d "%~dp0"
title Render Eraser

set "BLENDER=C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
if exist "%BLENDER%" goto punya_blender
echo Blender 5.2 tidak ada di lokasi standar.
echo Seret file blender.exe ke jendela ini, lalu tekan Enter.
set /p BLENDER=^> 
set "BLENDER=%BLENDER:"=%"
if not exist "%BLENDER%" goto gagal

:punya_blender
set "FFMPEG=ffmpeg"
where ffmpeg >nul 2>nul
if not errorlevel 1 goto punya_ffmpeg
if exist "ffmpeg.exe" set "FFMPEG=%~dp0ffmpeg.exe" & goto punya_ffmpeg
echo FFmpeg belum ada, download dulu...
curl -L -o ffmpeg.zip https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip
if errorlevel 1 goto gagal
mkdir ff_tmp 2>nul
tar -xf ffmpeg.zip -C ff_tmp
for /r ff_tmp %%F in (ffmpeg.exe) do if exist "%%F" copy /y "%%F" ffmpeg.exe >nul
if not exist ffmpeg.exe goto gagal
set "FFMPEG=%~dp0ffmpeg.exe"

:punya_ffmpeg
echo.
echo  1. Cek gambar  : 1 gambar tiap adegan (paling cepat, coba ini dulu)
echo  2. Tes video   : 360p, gerakan agak patah
echo  3. Final       : 1080x1920, EEVEE
echo  4. Final mewah : 1080x1920, Cycles, mirip preview, JAUH lebih lama
echo.
set "PILIH="
set /p PILIH=Pilih 1-4: 
if "%PILIH%"=="1" set "MODE=cek" & goto render
if "%PILIH%"=="2" set "MODE=tes" & set "FPS=12" & goto render
if "%PILIH%"=="3" set "MODE=final" & set "FPS=24" & goto render
if "%PILIH%"=="4" set "MODE=cycles" & set "FPS=24" & goto render
goto punya_ffmpeg

:render
"%BLENDER%" -b --factory-startup --python-exit-code 1 -P render.py -- %MODE%
if errorlevel 1 goto gagal
if "%MODE%"=="cek" goto cek

"%FFMPEG%" -y -framerate %FPS% -i "frames_%MODE%\%%05d.png" -i audio.mp3 -vf "subtitles=teks_layar.srt:force_style='FontName=Arial Black,FontSize=13,PrimaryColour=&H001FE1FF,OutlineColour=&H00000000,Outline=2,Alignment=2,MarginV=55'" -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -ar 44100 -movflags +faststart -shortest "eraser_%MODE%.mp4"
if errorlevel 1 goto gagal
echo.
echo SELESAI: eraser_%MODE%.mp4
start "" "eraser_%MODE%.mp4"
pause
exit /b 0

:cek
"%FFMPEG%" -y -framerate 1 -i "frames_cek\c%%03d.png" -vf "scale=270:480,tile=6x4" -frames:v 1 cek_adegan.png
if errorlevel 1 goto gagal
start "" cek_adegan.png
pause
exit /b 0

:gagal
echo.
echo GAGAL. Foto atau copy tulisan error di atas, lalu kirim ke Claude.
pause
exit /b 1
