# gtdbtoncbi
A script to convert gtdb taxonomies to accepted ncbi taxonomies for genome submissions.

## Preparing the script
Currently all file inputs are hardcoded into the python script. You will need to download and unzip the "bac120.metadata.tsv.gz" and "ar53.metadata.tsv.gz" from the gtdb website. These can be hardcoded into the script at lines 8 and 11, respectively. 

Your input file can be hardcoded into the scripy at line 14. 

## Running the script
Once you have hard coded in the files, running it is easy
```
python3 gtdbtoncbi.py
```

## Output
The script will produce some warnings before the useful outputs.

Here is the useful output, with the genome in column1 and the NCBI taxonomy in column2
```
0        UNKNOWN sp.
1        Archaea  sp.
2        Nitrososphaerota  sp.
3        Nitrososphaeria  sp.
517_19-CV-B1_S65_metabat_cov.47          Nitrosopumilales  sp.
517_21-TX-B1_S71_metabat_cov.81          Nitrosopumilaceae  sp.
517_5-MOM-B1_S13_metabat_cov.95          Nitrosopumilaceae  sp.
517_6-ASK-B1_S14_metabat_cov.30          Nitrosopumilaceae  sp.
```
