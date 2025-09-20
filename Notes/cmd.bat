mkdir voice_dataset
cd voice_dataset

for %%F in (open_chrome open_vscode clear_downloads show_cpu run_script) do (
    mkdir %%F
    cd %%F
    for /L %%N in (1,1,15) do echo. > sample%%N.wav
    cd..
)