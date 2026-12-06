@echo off
cd /d "%~dp0"
echo Passerelle VibeObs : adresse d'acces avec jeton (a ouvrir une fois sur le telephone) :
python passerelle.py --jeton
echo.
python passerelle.py
