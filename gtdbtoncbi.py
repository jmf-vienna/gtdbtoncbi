#This script should convert gtdb strings into valid ncbi species names for genome submissions
#It will take in the first 2 columns of gtdb files and outpout the same with ncbi taxonomy, valid for submission

import pandas as pd

#load in gtdb metadate file for bacteria
#hardcoded in for consistency
bacteria_metadata = pd.read_csv("ar53_metadata.tsv", sep="\t") #using archaea as a test file
#load in gtdb metadate file for archaea
#hardcoded in for consistency
archaea_metadata = pd.read_csv("ar53_metadata.tsv", sep="\t")
#load in your gtdb file
#hardcoded for now
query_df = pd.read_csv("gtdbtk.ar53.summary.test.tsv", sep="\t")

#select desired columns from both files
bacteria_taxon = bacteria_metadata[["gtdb_taxonomy", "ncbi_taxonomy"]]
archaea_taxon = archaea_metadata[["gtdb_taxonomy", "ncbi_taxonomy"]]

#merge into one dataframe
taxon = pd.concat([bacteria_taxon, archaea_taxon])

#split gtdb on ;
taxon[['gtdb_d','gtdb_p','gtdb_c','gtdb_o','gtdb_f','gtdb_g','gtdb_s']] = taxon['gtdb_taxonomy'].str.split(';',expand=True)
#split ncbi on ;
taxon[['ncbi_d','ncbi_p','ncbi_c','ncbi_o','ncbi_f','ncbi_g','ncbi_s']] = taxon['ncbi_taxonomy'].str.split(';',expand=True)

#drop full taxonomy columns
taxon = taxon.drop(['gtdb_taxonomy','ncbi_taxonomy'], axis=1)

#clear some dataframes to save memory (does really matter)
del archaea_metadata
del bacteria_metadata
del archaea_taxon
del bacteria_taxon
#now we have only the needed taxon dataframe


#load in gtdb output
#query_df = pd.read_csv("gtdbtk.ar53.summary.test.tsv", sep="\t")

#remove all rows but name and taxonomy
query_taxon = query_df[["user_genome", "classification"]]

#split taxonomy into columns
query_taxon[['gtdb_d','gtdb_p','gtdb_c','gtdb_o','gtdb_f','gtdb_g','gtdb_s']] = query_taxon['classification'].str.split(';',expand=True)

#drop taxonomy
query_taxon = query_taxon.drop('classification', axis=1)

#loop through dataframe now
for index, row in query_taxon.iterrows():
#store the
    #
    #species check
    if row['gtdb_s'] == 's__':
        #add next iterative here
        #print("not gtdb species")
        pass

        if row['gtdb_g'] == 'g__':
            #print("not gtdb genus")
            pass

            if row['gtdb_f'] == 'f__':
                #print("not gtdb family")
                pass

                if row['gtdb_o'] == 'o__':
                    #print("not gtdb order")
                    pass

                    if row['gtdb_c'] == 'c__':
                        #print("not gtdb class")
                        pass

                        if row['gtdb_p'] == 'p__':
                            #print("not gtdb phylum")
                            pass

                            if row['gtdb_d'] == "d__":
                                print(row['user_genome'], "\t", "UNKNOWN sp.")

                            else:
                                taxon_series = (taxon[taxon.gtdb_d == row['gtdb_d']].iloc[0])

                                print(row['user_genome'], "\t", taxon_series.iloc[7].removeprefix("d__"), " sp.")

                        else:
                            # grab tax string
                            taxon_series = (taxon[taxon.gtdb_p == row['gtdb_p']].iloc[0])

                            print(row['user_genome'], "\t", taxon_series.iloc[8].removeprefix("p__"), " sp.")

                    else:
                        # grab tax string
                        taxon_series = (taxon[taxon.gtdb_c == row['gtdb_c']].iloc[0])

                        if taxon_series.iloc[9] == "c__":
                            #print("not ncbi class")
                            pass

                            if taxon_series.iloc[8] == "p__":
                                #print("not ncbi phylum")
                                pass

                                if taxon_series.iloc[7] == "d__":
                                    print(row['user_genome'], "\t", "UNKNOWN sp.")

                                else:
                                    taxon_series = (taxon[taxon.gtdb_d == row['gtdb_d']].iloc[0])

                                    print(row['user_genome'], "\t", taxon_series.iloc[7].removeprefix("d__"), " sp.")

                            else:
                                print(row['user_genome'], "\t", taxon_series.iloc[8].removeprefix("p__"), " sp.")
                        else:
                            print(row['user_genome'], "\t", taxon_series.iloc[9].removeprefix("c__"), " sp.")

                else:
                    # grab tax string
                    taxon_series = (taxon[taxon.gtdb_o == row['gtdb_o']].iloc[0])

                    if taxon_series.iloc[10] == "o__":
                        #print("not ncbi order")
                        pass

                        if taxon_series.iloc[9] == "c__":
                            #print("not ncbi class")
                            pass

                            if taxon_series.iloc[8] == "p__":
                                #print("not ncbi phylum")
                                pass

                                if taxon_series.iloc[7] == "d__":
                                    print(row['user_genome'], "\t", "UNKNOWN sp.")

                                else:
                                    taxon_series = (taxon[taxon.gtdb_d == row['gtdb_d']].iloc[0])

                                    print(row['user_genome'], "\t", taxon_series.iloc[7].removeprefix("d__"), " sp.")

                            else:
                                print(row['user_genome'], "\t", taxon_series.iloc[8].removeprefix("p__"), " sp.")
                        else:
                            print(row['user_genome'], "\t", taxon_series.iloc[9].removeprefix("c__"), " sp.")
                    else:
                        print(row['user_genome'], "\t", taxon_series.iloc[10].removeprefix("o__"), " sp.")

            else:
                # grab tax string
                taxon_series = (taxon[taxon.gtdb_f == row['gtdb_f']].iloc[0])

                if taxon_series.iloc[11] == "f__":
                    #print("not ncbi family")
                    pass

                    if taxon_series.iloc[10] == "o__":
                        #print("not ncbi order")
                        pass

                        if taxon_series.iloc[9] == "c__":
                            #print("not ncbi class")
                            pass

                            if taxon_series.iloc[8] == "p__":
                                #print("not ncbi phylum")
                                pass
                                if taxon_series.iloc[7] == "d__":
                                    print(row['user_genome'], "\t", "UNKNOWN sp.")

                                else:
                                    taxon_series = (taxon[taxon.gtdb_d == row['gtdb_d']].iloc[0])

                                    print(row['user_genome'], "\t", taxon_series.iloc[7].removeprefix("d__"), " sp.")

                            else:
                                print(row['user_genome'], "\t", taxon_series.iloc[8].removeprefix("p__"), " sp.")
                        else:
                            print(row['user_genome'], "\t", taxon_series.iloc[9].removeprefix("c__"), " sp.")
                    else:
                        print(row['user_genome'], "\t", taxon_series.iloc[10].removeprefix("o__"), " sp.")
                else:
                    print(row['user_genome'], "\t", taxon_series.iloc[11].removeprefix("f__"), " sp.")

        else:
            # grab tax string
            taxon_series = (taxon[taxon.gtdb_g == row['gtdb_g']].iloc[0])

            if taxon_series.iloc[12] == "g__":
                #print("not ncbi genus")
                pass

                if taxon_series.iloc[11] == "f__":
                    #print("not ncbi family")
                    pass

                    if taxon_series.iloc[10] == "o__":
                        #print("not ncbi order")
                        pass

                        if taxon_series.iloc[9] == "c__":
                            #print("not ncbi class")
                            pass

                            if taxon_series.iloc[8] == "p__":
                                #print("not ncbi phylum")
                                pass

                                if taxon_series.iloc[7] == "d__":
                                    print(row['user_genome'], "\t", "UNKNOWN sp.")

                                else:
                                    taxon_series = (taxon[taxon.gtdb_d == row['gtdb_d']].iloc[0])

                                    print(row['user_genome'], "\t", taxon_series.iloc[7].removeprefix("d__"), " sp.")

                            else:
                                print(row['user_genome'], "\t", taxon_series.iloc[8].removeprefix("p__"), " sp.")
                        else:
                            print(row['user_genome'], "\t", taxon_series.iloc[9].removeprefix("c__"), " sp.")
                    else:
                        print(row['user_genome'], "\t", taxon_series.iloc[10].removeprefix("o__"), " sp.")
                else:
                    print(row['user_genome'], "\t", taxon_series.iloc[11].removeprefix("f__"), " sp.")
            else:
                print(row['user_genome'], "\t", taxon_series.iloc[12].removeprefix("g__"), " sp.")

    else:
        #grab tax string
        taxon_series = (taxon[taxon.gtdb_s == row['gtdb_s']].iloc[0])

        #check to see if valid
        if taxon_series.iloc[13] == "s__":
            #print("not ncbi species")
            pass
            if taxon_series.iloc[12] == "g__":
                #print("not ncbi genus")
                pass

                if taxon_series.iloc[11] == "f__":
                    #print("not ncbi family")
                    pass

                    if taxon_series.iloc[10] == "o__":
                        #print("not ncbi order")
                        pass

                        if taxon_series.iloc[9] == "c__":
                            print("not ncbi class")

                            if taxon_series.iloc[8] == "p__":
                                #print("not ncbi phylum")
                                pass

                                if taxon_series.iloc[7] == "d__":
                                    print(row['user_genome'], "\t", "UNKNOWN sp.")

                                else:
                                    taxon_series = (taxon[taxon.gtdb_d == row['gtdb_d']].iloc[0])

                                    print(row['user_genome'], "\t", taxon_series.iloc[7].removeprefix("d__"), " sp.")

                            else:
                                print(row['user_genome'], "\t", taxon_series.iloc[8].removeprefix("p__"), " sp.")
                        else:
                            print(row['user_genome'], "\t", taxon_series.iloc[9].removeprefix("c__"), " sp.")
                    else:
                        print(row['user_genome'], "\t", taxon_series.iloc[10].removeprefix("o__"), " sp.")
                else:
                    print(row['user_genome'], "\t", taxon_series.iloc[11].removeprefix("f__"), " sp.")
            else:
                print(row['user_genome'], "\t", taxon_series.iloc[12].removeprefix("g__"), " sp.")
        else:
            print(row['user_genome'], "\t", taxon_series.iloc[13].removeprefix("s__"), " sp.")
