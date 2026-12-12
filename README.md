## Enzyme Classifier

This project was submitted for the individual project assessment as part of the Data Science and Machine Learning module on the first year of the SWBio DTP.

### Requirements
---
1. uv
    - A package manager, available [here](https://docs.astral.sh/uv/)
2. python
    - This has been written and tested using python 3.14.10

### Instructions
---
1. Clone the notebook to your machine with<br>
    ```git clone https://github.com/jhowell-99/enzyme-classifier```
2. Enter the repo<br>
    ```cd enzyme-classifier```
3. If on Mac:<br>
    ```source .venv/bin/activate```<br>
    If on Windows (powershell)<br>
    ```.venv\Scripts\Activate.ps1```
3. Create the python environment required<br>
    ```uv sync```
4. Change directory<br>
    ```cd src```
5. Make the data wrapper script exectuable<br>
    ```chmod u+x data_wrapper_script.sh ``
6. Run the data wrapper script<br>
    ```./data_wrapper_script.sh```

This will download and process all the data required to run the two notebooks. You must select the enzyme-classifier environment as your jupyter kernel.

```/src/eda.ipynb```
- This contains the exploratory data analysis completed before model creation.
- This can be run top to bottom with commentary alongside the various plots.

```/src/building_models.ipynb```
- 3 different ML models were built to try and address the enzyme classification challenge.
- The notebook takes around 2 minutes to run start to finish on an M5 macbook with 16 cores.

### Datasets
---
1. All sequences in the [PDB](https://www.rcsb.org/downloads/fasta?)
2. EC classified enzymes from [SIFTS](https://www.ebi.ac.uk/pdbe/docs/sifts/quick.html)

### Potential Issues
---
- The initial data download from the rcsb can occasionally fail, returning a ```ConnectionRefusedError```.
- This hasn't occurred particularly often during testing and will succeed when you run the script a second time.