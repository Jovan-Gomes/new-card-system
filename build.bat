@echo off
echo Building Petrol Pump Card System...
pip install -r requirements.txt
pyinstaller --noconsole --onefile --name "PetrolCardSystem" ^
--add-data "ui/style.qss;ui" ^
--add-data "fonts/*;fonts" ^
--add-data "assets/*;assets" ^
--icon "assets/temp_logo.jpg" ^
main.py
echo Build complete! Check the 'dist' folder.
pause
