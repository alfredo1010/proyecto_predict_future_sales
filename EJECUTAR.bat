@echo off
cd /d "%~dp0"
py -3.12 -m venv .venv || goto error
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt || goto error
python -m ipykernel install --user --name pfs-proyecto --display-name "Python PFS" || goto error
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.kernel_name=pfs-proyecto notebooks/04_model_training_n_tunning.ipynb || goto error
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.kernel_name=pfs-proyecto notebooks/05_inference_calculation.ipynb || goto error
echo Listo. Revisar reports y models.
pause
exit /b 0
:error
echo Error. Compartir el mensaje de esta ventana.
pause
exit /b 1
