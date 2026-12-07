col_to_rename = {
    'Code département':'departement_code',
    'Code du département':'departement_code',
                     
    'Libellé du département':'departement_lbl',
    'Département':'departement_lbl',
    'Libellé département':'departement_lbl',

    'Code de la circonscription':'circonscription_code',
    'Code circonscription':'circonscription_code',
    'Code circonscription législative':'circonscription_code',

    'Libellé circonscription':'circonscription_lbl',
    'Nom_de_la_Circonscription':'circonscription_lbl',
    'Libellé de la circonscription':'circonscription_lbl',
    'Libellé circonscription législative':'circonscription_lbl',

    'Numéro de panneau':'panneau_num',
    'N° dépôt':'depot_num',

    'Nom du candidat':'candidat_nom',
    'Nom':'candidat_nom',
    'Nom candidat':'candidat_nom',

    'Prénom du candidat':'candidat_prenom',
    'Prénom':'candidat_prenom',
    'Prénom candidat':'candidat_prenom',

    'Date de naissance du candidat':'candidat_date_naissance',

    'Sexe du candidat':'candidat_sexe',
    'Sexe candidat':'candidat_sexe',
    'Sexe':'candidat_sexe',
    
    'Sortant':'candidat_sortant',

    'Profession':'candidat_profession',

    'Nom remplaçant':'remplacant_nom',
    'Prénom remplaçant':'remplacant_prenom',
    'Date de naissance remplaçant':'remplacant_date_naissance',
    'Sexe remplaçant':'remplacant_sexe',
    'Sortant remplaçant':'remplacant_sortant',

    'Code nuance':'nuance_code',
    'Nuance':'nuance_code',
    'Nuance candidat':'nuance_code',
    'Nuance du candidat':'nuance_lbl',

    '% Abs/Ins':'pct_abstentions_inscrits',
    '% Abstentions':'pct_abstentions',
    '% Blancs/inscrits':'pct_blancs_inscrits',
    '% Blancs/votants':'pct_blancs_votants',
    '% BlNuls/Ins':'pct_blancsnuls_inscrits',
    '% BlNuls/Vot':'pct_blancsnuls_votants',
    '% Nuls/inscrits':'pct_nuls_inscrits',
    '% Nuls/votants':'pct_nuls_votants',
    '% Exp/Ins':'pct_exprimes_inscrits',
    '% Exp/Vot':'pct_exprimes_votants',
    '% Exprimés/inscrits':'pct_exprimes_inscrits',
    '% Exprimés/votants':'pct_exprimes_votants',
    '% Voix/Exp':'pct_voix_exprimes',
    '% Voix/exprimés':'pct_voix_exprimes',
    '% Voix/Ins':'pct_voix_inscrits',
    '% Voix/inscrits':'pct_voix_inscrits',
    '% Vot/Ins':'pct_votants_inscrits',
    '% Votants':'pct_votants',

    'Abstentions':'nb_abstentions',
    'Blancs':'nb_blancs',
    'Blancs et nuls':'nb_blancsnuls',
    'Exprimés':'nb_exprimes',
    'Inscrits':'nb_inscrits',
    'Nuls':'nb_nuls',
    'Voix':'nb_voix',
    'Votants':'nb_votants',
    
    'Elu':'candidat_elu'
                }
                
cols_pct = [
    'pct_abstentions_inscrits',
    'pct_blancs_inscrits',
    'pct_blancs_votants',
    'pct_nuls_inscrits',
    'pct_nuls_votants',
    'pct_blancsnuls_inscrits',
    'pct_blancsnuls_votants',
    'pct_exprimes_inscrits',
    'pct_exprimes_votants',
    'pct_votants_inscrits',
    'pct_voix_exprimes',
    'pct_voix_inscrits'
]

# BOUTRIN	Louis à passer en BOUTRIN Georges Louis
# BRIVARY	Anne à passer en BRIVARY	Anne-Isabelle
# CAROLE	Francis à passer en CAROLE	Luc Francis
# FLEURY	Michel à passer en FLEURY	Michel Guillaume
# VIAULE	Serge à passer en VIAULE	Sergi
# LOMBARD	Didier, Michel à passer en LOMBARD Didier
# CASSETTE	Danielle à passer en CASSETTE	Danièle
# DEROCHE	François DEROCHE à passer en 	François-Xavier
# CAMONIN	Jean CAMONIN à passer en 	Jean-Louis
# GRAU	Lucile et GRAU	Lucila semblent des personnes différentes


# Define the corrections once
FIRSTNAME_CORRECTIONS = [
    ('BOUTRIN', 'Louis', 'Georges Louis'),
    ('BRIVARY', 'Anne', 'Anne-Isabelle'),
    ('CAROLE', 'Francis', 'Luc Francis'),
    ('FLEURY', 'Michel', 'Michel Guillaume'),
    ('VIAULE', 'Serge', 'Sergi'),
    ('LOMBARD', 'Didier, Michel', 'Didier'),
    ('DEROCHE', 'François', 'François-Xavier'),
    ('CASSETTE', 'Danielle', 'Danièle'),
    ('CAMONIN', 'Jean', 'Jean-Louis'),
    ('JEANDENAND', 'Floriane', 'Florianne'),
    ('BARONNE MARIE LOUISE MARIANI', '', 'Marie Louise'),
    ('BARON MARIANI', '', 'Antoine'),
]

LASTNAME_CORRECTIONS = [
    ('FOUDRINIER', 'Thea', 'FOURDRINIER'),
    ('CHALEIL  DOSRAMOS', 'Kevin', 'CHALEIL DOS RAMOS'),
    ('CHALEIL    DOS RAMOS', 'Kevin', 'CHALEIL DOS RAMOS'),
    ('BARONNE MARIE LOUISE MARIANI', 'Marie Louise', 'BARONNE MARIANI'),
]

DATES_CORRECTIONS = [
    ('VIANCIN', 'Maxime', '19/03/1990'),
    ('MORA','Pascal','21/10/1972'),
    ('ALAME','Ghina','01/01/1983'),
    ('COLLON','Stephane','21/08/1979'),
]

# Certains candidats n'ont pas le prénom ecrit pareil d'une candidature à l'autre, besoin de clean :
clean_prenoms = {    
    'Ahamada':  'Ahumad',
    'A.Catherine':  'Anne Catherine',
    'A.Laure':  'Anne Laure',
    'A.Marie':  'Anne Marie',
    'Danielle':  'Danielle',
    'Didier, michel':  'Didier',
    'Florence Jacqueline Chantal':  'Florence',
    'J.Felix':  'Jean Felix',
    'J.François':  'Jean Francois',
    'J.Francois':  'Jean Francois',
    'J.Marc':  'Jean Marc',
    'Jean Marc':  'Jean Marc',
    'J.Yves':  'Jean Yves',
    'J.Carles':  'Jean Carles',
    'J.Claude':  'Jean Claude',
    'Jean Claude':  'Jean Claude',
    'Jean Jacques':  'Jean Jacques',
    'J.Lin':  'Jean Lin',
    'J.Louis':  'Jean Louis',
    'J.Loup':  'Jean Loup',
    'J. Luc':  'Jean Luc',
    'J.Luc':  'Jean Luc',
    'J.Marie':  'Jean Marie',
    'J.Michel':  'Jean Michel',
    'J.Paul':  'Jean Paul',
    'J.Philippe':  'Jean Philippe',
    'J.Pierre':  'Jean Pierre',
    'Jean Yves':  'Jean Yves',
    'Francis':  'Luc Francis',
    'M.Helene':  'Marie Helene',
    'M.Josee':  'Marie Jose',
    'M.Michele':  'Marie Michele',
    'M.Renee':  'Marie Renee',
    'M.Thérèse':  'Marie Therese',
    'Michele Marie Rose Albertine':  'Michele',
    'M.Claude':  'Marie Claude',
    'M.Louise':  'Marie Louise',
    'M. Christine':  'Marie Christine',
    'M.Claire':  'Marie Claire',
    'M.France':  'Marie France',
    'M.George':  'Marie George'
}

dates_t1 = {2002: '2002-06-09',
            2007: '2007-06-10',
            2012: '2012-06-10',
            2017: '2017-06-11',
            2022: '2022-06-12',
            2024: '2024-06-25'
           }


ordre = [
    'scrutin_annee',
    'departement_code',
    'departement_lbl',
    'circonscription_code',
    'circonscription_lbl',
    'depot_num',
    'panneau_num',
    
    'candidat_id',
    'candidat_nom',
    'candidat_prenom',
    'candidat_sexe',
    'candidat_date_naissance',
    'candidat_age',
    'candidat_profession',
    'candidat_sortant',
    'nuance_code',
    'nuance_lbl',
    
    'remplacant_id',
    'remplacant_nom',
    'remplacant_prenom',
    'remplacant_sexe',
    'remplacant_date_naissance',
    'remplacant_age',
    'remplacant_sortant',
    
    'nb_inscrits',
    'nb_votants',
    
    'nb_exprimes',
    'pct_exprimes_inscrits',
    'pct_exprimes_votants',
    'pct_votants_inscrits',
    
    'nb_abstentions',
    'pct_abstentions_inscrits',
    
    'nb_blancs',
    'pct_blancs_inscrits',
    'pct_blancs_votants',
    
    'nb_nuls',
    'pct_nuls_inscrits',
    'pct_nuls_votants',
    
    'nb_blancsnuls',
    'pct_blancsnuls_inscrits',
    'pct_blancsnuls_votants',
    
    'nb_voix',
    'pct_voix_exprimes',
    'pct_voix_inscrits',
    'candidat_elu'
]