import sys
import os
import pandas as pd
import numpy as np
import re
from typing import List
import unicodedata
from uuid import uuid5, NAMESPACE_DNS


def transpose_columns(df,fixed_cols,sep_col = "."):
    '''
    Retourne le dataframe avec les colonnes non fixes pivotées

            Parameters:
                   df: dataframe source
                   fixed_cols: colonnes fixes à conserver
                   sep_col: le séparateur entre le nom de colonne et le numéro (ex: "." si la colonne est "Colonne.1")

            Returns:
                    result: le dataframe final avec les colonnes pivotées
    '''
    # Colonnes répétées
    repeated_cols = [c for c in df.columns if c not in fixed_cols]

    sep_escaped = re.escape(sep_col)
    # Récupération des noms de base
    base_names = sorted({
        re.sub(rf"{sep_escaped}\d+$", "", col)
        for col in repeated_cols
    })
    
    # Nombre de groupes
    nb_groups = max(
        int(re.search(rf"{sep_escaped}(\d+)$", c).group(1))
        if re.search(rf"{sep_escaped}(\d+)$", c)
        else 0
        for c in repeated_cols
    ) + 1
    
    dfs = []
    
    for i in range(nb_groups):
    
        cols = {}
        for base in base_names:
    
            col_name = base if i == 0 else f"{base}{sep_col}{i}"
    
            if col_name in df.columns:
                cols[col_name] = base
    
        tmp = df[fixed_cols].copy()
    
        for old_name, new_name in cols.items():
            tmp[new_name] = df[old_name]
    
        dfs.append(tmp)
    
    result = pd.concat(dfs, ignore_index=True)
    result = result.dropna(
        subset=base_names,
        how="all"
    )
    return result
    
def pct_cols(df):
    '''
    transforme les colonnes contenant "%" en float

            Parameters:
                    df: dataframe source

            Returns:
                    df: le dataframe transformé
    '''
    pct_cols = [c for c in df.columns if "%" in c]

    for col in pct_cols:
        df[col] = (
            pd.to_numeric(
                df[col]
                    .astype(str)
                    .str.replace("%", "", regex=False)
                    .str.replace(",", ".", regex=False),
                errors="coerce"
            )
        )
    return df
    
def harmonize_sex(df,col):
    '''
    harmonise les colonnes sexe en F/M

            Parameters:
                    df: dataframe source
                    col: la colonne à transformer

            Returns:
                    df: le dataframe transformé
    '''
    df[col] = df[col].map({'FEMININ':'F' ,'MASCULIN':'M'})
    return df
    
def normalize_name_columns(
    df: pd.DataFrame,
    columns_to_normalize: List[str]
) -> pd.DataFrame:
    """
    Normalize name columns in a DataFrame by applying uppercase/title case and stripping whitespace.
    
    This function applies:
    - Uppercase and strip to columns containing 'nom_' (last names)
    - Title case and strip to columns containing 'prenom_' (first names)
    - Remove accents from all characters
    - Replace hyphens with spaces
    
    Args:
        df: The DataFrame to normalize.
        columns_to_normalize: List of column names to normalize.
    
    Returns:
        pd.DataFrame: The DataFrame with normalized columns (modified in place).
    """
    
    for col in columns_to_normalize:
        if col in df.columns:
            # Remove accents
            df[col] = df[col].apply(
                lambda x: unicodedata.normalize('NFD', str(x))
                .encode('ascii', 'ignore')
                .decode('utf-8') if pd.notna(x) else x
            )
            # Replace hyphens with spaces
            df[col] = df[col].str.replace('-', ' ', regex=False)
            # Replace ',' with empty value
            df[col] = df[col].str.replace(',', '', regex=False)
            
            if '_prenom' in col:
                df[col] = df[col].str.title().str.strip()
            elif 'nom' in col:
                df[col] = df[col].str.upper().str.strip()
    
    return df
    
def correct_prenom_spec(
    dataframes: List[pd.DataFrame],
    corrections: List[tuple[str, str, str]]
) -> None:
    """
    Corrects 'candidat_prenom' and 'remplacant_prenom' values in multiple DataFrames based on matching criteria.
    
    This function updates the 'candidat_prenom' and 'remplacant_prenom' column in-place for rows where both
    'nom' and 'prenom' match the specified criteria.
    
    Args:
        dataframes: List of pandas DataFrames to apply corrections to.
        corrections: List of tuples containing (last_name, old_first_name, new_first_name).
    
    Returns:
        None: Modifies DataFrames in-place.
    
    Example:
        >>> corrections = [('FLEURY', 'Michel', 'Michel Guillaume')]
        >>> correct_prenom_spec([df1, df2], corrections)
    """
    for df in dataframes:
        for nom, old_prenom, new_prenom in corrections:
            mask = (df['candidat_nom'] == nom) & (df['candidat_prenom'] == old_prenom)
            df.loc[mask, 'candidat_prenom'] = new_prenom
            if 'remplacant_nom' in df.columns:
                mask = (df['remplacant_nom'] == nom) & (df['remplacant_prenom'] == old_prenom)
                df.loc[mask, 'remplacant_prenom'] = new_prenom
                
def correct_nom_spec(
    dataframes: List[pd.DataFrame],
    corrections: List[tuple[str, str, str]]
) -> None:
    """
    Corrects 'candidat_nom' and 'remplacant_nom' values in multiple DataFrames based on matching criteria.
    
    This function updates the 'candidat_nom' and 'remplacant_nom' column in-place for rows where both
    'nom' and 'nom' match the specified criteria.
    
    Args:
        dataframes: List of pandas DataFrames to apply corrections to.
        corrections: List of tuples containing (last_name, old_first_name, new_first_name).
    
    Returns:
        None: Modifies DataFrames in-place.
    
    Example:
        >>> corrections = [('FOUDRINIER', 'Thea', 'FOURDRINIER'),]
        >>> correct_nom_spec([df1, df2], corrections)
    """
    for df in dataframes:
        for old_nom, prenom, new_nom in corrections:
            mask = (df['candidat_prenom'] == prenom) & (df['candidat_nom'] == old_nom)
            df.loc[mask, 'candidat_nom'] = new_nom
            if 'remplacant_nom' in df.columns:
                mask = (df['remplacant_prenom'] == prenom) & (df['remplacant_nom'] == old_nom)
                df.loc[mask, 'remplacant_nom'] = new_nom
                
def correct_datenaissance_spec(
    dataframes: List[pd.DataFrame],
    corrections: List[tuple[str, str, str]]
) -> None:
    """
    Corrects 'date_naissance' values in multiple DataFrames based on matching criteria.
    
    This function updates the 'candidat_date_naissance' and 'remplacant_date_naissance' column in-place for rows where both
    'nom' and 'prenom' match the specified criteria.
    
    Args:
        dataframes: List of pandas DataFrames to apply corrections to.
        corrections: List of tuples containing (last_name, old_first_name, new_first_name).
    
    Returns:
        None: Modifies DataFrames in-place.
    
    Example:
        >>> corrections = [('VIANCIN','Maxime','1990-03-19')]
        >>> correct_datenaissance_spec([df1, df2], corrections)
    """
    for df in dataframes:
        for nom, prenom, date_naissance in corrections:
            mask = (df['candidat_nom'] == nom) & (df['candidat_prenom'] == prenom)
            df.loc[mask, 'candidat_date_naissance'] = date_naissance
            if 'remplacant_nom' in df.columns:
                mask = (df['remplacant_nom'] == nom) & (df['remplacant_prenom'] == prenom)
                df.loc[mask, 'remplacant_date_naissance'] = date_naissance
                
def apply_prenom_cleaning(
    dataframes: Dict[str, pd.DataFrame],
    columns: List[str],
    cleaning_function: callable
) -> None:
    """
    Apply a cleaning function to specified columns across multiple DataFrames in-place.
    
    This function iterates through a dictionary of DataFrames and applies a cleaning
    function to specified columns, falling back to original values if cleaning fails.
    
    Args:
        dataframes: Dictionary mapping DataFrame names to DataFrame objects.
        columns: List of column names to clean in each DataFrame.
        cleaning_function: Function to apply for cleaning the column values.
    
    Returns:
        None: Modifies DataFrames in-place.
    
    Example:
        >>> dfs = {'df1': pd.DataFrame({'prenom': ['JEAN', 'MARIE']})}
        >>> apply_prenom_cleaning(dfs, ['prenom'], str.lower)
    """
    for df_name, df in dataframes.items():
        for column in columns:
            if column in df.columns:
                df[column] = (
                    df[column]
                    .map(cleaning_function, na_action='ignore')
                    .fillna(df[column])
                )
                
def add_new_candidates_id(df_id,new_df, cols=['candidat_nom', 'candidat_prenom', 'candidat_date_naissance']):
    '''
    ajoute les nouveaux candidats au df générant les ids

            Parameters:
                    df_id: dataframe générant les ids
                    new_df: le dataframe qui contient les nouveaux candidats à considérer
                    col: les colonnes à prendre en compte (candidat ou remplacant)
    '''
    trios_values = new_df[cols].drop_duplicates()
    trios_values.rename(columns={'remplacant_nom':'candidat_nom', 'remplacant_prenom':'candidat_prenom', 'remplacant_date_naissance':'candidat_date_naissance'}, inplace = True)
    new_trios = trios_values.merge(
        df_id[['candidat_nom', 'candidat_prenom', 'candidat_date_naissance']], 
        on=['candidat_nom', 'candidat_prenom', 'candidat_date_naissance'],
        how='left',
        indicator=True
    ).query('_merge == "left_only"').drop(columns=['_merge'])
    if len(new_trios) > 0:
        new_trios.insert(0, 'candidat_id', range(len(df_id) + 1, len(df_id) + len(new_trios) + 1))
        df_id = pd.concat([df_id, new_trios], ignore_index=True)
    print('{0} candidats ajoutés'.format(len(new_trios)))
    return df_id
    
def extract_nom(val):
    mots = val.split()

    if len(mots) < 3:
        return None

    # deuxième mot
    nom = mots[1]

    # si longueur <= 3, concatène avec le mot suivant
    if len(nom) <= 3 and len(mots) > 2:
        nom = f"{nom} {mots[2]}"

    return nom
    
def add_new_candidates_uuid(
    df_id,
    new_df,
    cols=['candidat_nom', 'candidat_prenom', 'candidat_date_naissance']
):
    """
    Ajoute les nouveaux candidats au référentiel des ids.

    Parameters
    ----------
    df_id : pd.DataFrame
        Référentiel des candidats contenant la colonne candidat_id.

    new_df : pd.DataFrame
        DataFrame contenant les candidats à prendre en compte.

    cols : list[str]
        Colonnes permettant d'identifier un candidat.
        Peut être utilisé aussi bien pour les candidats que pour les remplaçants.

    Returns
    -------
    pd.DataFrame
        Référentiel mis à jour.
    """

    # Récupération des valeurs distinctes
    trios_values = new_df[cols].drop_duplicates().copy()

    # Harmonisation éventuelle des colonnes remplaçant -> candidat
    trios_values = trios_values.rename(columns={
        'remplacant_nom': 'candidat_nom',
        'remplacant_prenom': 'candidat_prenom',
        'remplacant_date_naissance': 'candidat_date_naissance'
    })

    # Recherche des nouveaux candidats
    new_trios = (
        trios_values.merge(
            df_id[
                [
                    'candidat_nom',
                    'candidat_prenom',
                    'candidat_date_naissance'
                ]
            ],
            on=[
                'candidat_nom',
                'candidat_prenom',
                'candidat_date_naissance'
            ],
            how='left',
            indicator=True
        )
        .query('_merge == "left_only"')
        .drop(columns=['_merge'])
    )

    if len(new_trios) > 0:

        def build_uuid(row):
            key = (
                f"{row['candidat_nom']}|"
                f"{row['candidat_prenom']}|"
                f"{row['candidat_date_naissance']}"
            )

            return str(uuid5(NAMESPACE_DNS, key))

        new_trios.insert(
            0,
            "candidat_id",
            new_trios.apply(build_uuid, axis=1)
        )

        df_id = pd.concat(
            [df_id, new_trios],
            ignore_index=True
        )

    print(f"{len(new_trios)} candidats ajoutés")

    return df_id
    
def en_nombre(serie):
    s = (serie.astype(str)
              .str.replace(r"[\s%\-]", "", regex=True)     # enlève espaces et % et -
              .str.replace(",", ".", regex=False))       # virgule décimale -> point
    return pd.to_numeric(s, errors="coerce").astype("float64")