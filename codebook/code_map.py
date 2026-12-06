# code_map.py

# hand built map of concepts to codes, by framework
# copied from the code map in pilot/PILOT_CODEBOOK.md, then reconciled with pilot_codebook.py

# yes codes, a match says the statement is antisemitic
YES = {
    "Collective blame": {
        "IHRA": ["D2COLLECTIVEBLAME", "E11COLLECTIVEBLAME"],
        "Nexus": ["N3COLLECTIVEBLAME", "N4HIDDENCONSPIRACY", "N4ISRAELHAND", "N7COLLECTIVEGUILT"],
        "JDA": ["B7COLLECTIVEBLAME", "B7ISRAELAGENT"],
    },
    "Conspiracy and hidden agendas": {
        "IHRA": ["D2CONSPIRACY", "E2CONSPIRACY", "E2COLLECTIVEPOWER"],
        "Nexus": ["N2CONSPIRACY", "N4HIDDENCONSPIRACY"],
        "JDA": ["A2CONSPIRACY", "A2HIDDENPOWER", "A2COLLECTIVEAGENDA", "A4ROTHSCHILD"],
    },
    "Control of media": {
        "IHRA": ["E2CONTROLMEDIA"],
        "Nexus": ["N2CONTROLMEDIA"],
        "JDA": ["A2CONTROLMEDIA"],
    },
    "Control of economy": {
        "IHRA": ["E2CONTROLECONOMY"],
        "Nexus": ["N2CONTROLECONOMY"],
        "JDA": [],
    },
    "Control of government": {
        "IHRA": ["E2CONTROLGOV"],
        "Nexus": ["N2CONTROLGOV"],
        "JDA": ["A2CONTROLGOV"],
    },
    "Control of other institutions": {
        "IHRA": ["E2CONTROLOTHER"],
        "Nexus": ["N2CONTROLOTHER"],
        "JDA": [],
    },
    "Double standard applied to Israel": {
        "IHRA": ["E8DOUBLESTANDARD"],
        "Nexus": ["N12DOUBLESTANDARD"],
        "JDA": [],
    },
    "Dual loyalty trope": {
        "IHRA": ["E6ISRAELLOYALTY", "E6GLOBALLOYALTY"],
        "Nexus": ["N5LOYALTY"],
        "JDA": ["A2LOYALTY", "A3UNPATRIOTIC", "B9ISRAELLOYALTY"],
    },
    "Denial of Jewish self-determination": {
        "IHRA": ["E7JEWISHRIGHTS"],
        "Nexus": ["N10SELFDETERMINATION", "N11JEWISHRIGHTSDEFINE", "N11SELFDETERMINATION", "N11JEWISHRIGHTS"],
        "JDA": ["B10JEWISHRIGHTS"],
    },
    "Israel as racist endeavor": {
        "IHRA": ["E7ISRAELRACIST"],
        "Nexus": [],
        "JDA": [],
    },
    "Holocaust denial": {
        "IHRA": ["E4HOLOCAUSTDENIAL", "E5HOLOCAUSTINVENT"],
        "Nexus": [],
        "JDA": ["A5HOLOCAUSTDENIAL"],
    },
    "Holocaust minimization": {
        "IHRA": ["E4HOLOCAUSTMINIMIZE", "E4HOLOCAUSTINTENT"],
        "Nexus": [],
        "JDA": ["A5HOLOCAUSTMINIMIZE"],
    },
    "Holocaust mechanism denial": {
        "IHRA": ["E4HOLOCAUSTMECHANISM", "E4HOLOCAUSTINTENT"],
        "Nexus": [],
        "JDA": ["A5HOLOCAUSTMECHANISM"],
    },
    "Holocaust exaggeration accusation": {
        "IHRA": ["E4HOLOCAUSTINTENT", "E5HOLOCAUSTINVENT", "E5HOLOCAUSTEXAGGERATE"],
        "Nexus": [],
        "JDA": [],
    },
    "Nazi comparison": {
        "IHRA": ["E10ISRAELNAZI"],
        "Nexus": [],
        "JDA": [],
    },
    "Classic antisemitic symbols applied to Israel": {
        "IHRA": ["E9CHARACTERIZEISRAEL"],
        "Nexus": [],
        "JDA": ["B6CHARACTERIZEISRAEL"],
    },
    "Classic antisemitic symbols": {
        "IHRA": ["E9CLASSICSYMBOL", "E9JESUSKILLING", "E9BLOODLIBEL"],
        "Nexus": [],
        "JDA": ["A2DISEASE"],
    },
    "Exaggerating Israel's influence": {
        "IHRA": [],
        "Nexus": [],
        "JDA": ["A4ISRAELINFLUENCE"],
    },
    "Requiring Jews to condemn Israel": {
        "IHRA": [],
        "Nexus": [],
        "JDA": ["B8FORCECONDEMN"],
    },
    "Violence": {
        "IHRA": ["E1VIOLENCE"],
        "Nexus": ["N8VIOLENCE"],
        "JDA": [],
    },
    "Incitement to violence": {
        "IHRA": [],
        "Nexus": ["N9INCITEMENT"],
        "JDA": [],
    },
    "Stereotyping": {
        "IHRA": ["D2STEREOTYPE", "E2STEREOTYPE"],
        "Nexus": [],
        "JDA": ["A1ESSENTIAL"],
    },
    "Dehumanization": {
        "IHRA": ["E2DEHUMANIZATION"],
        "Nexus": [],
        "JDA": [],
    },
    "Demonization": {
        "IHRA": ["E2DEMONIZE"],
        "Nexus": [],
        "JDA": ["A2EVIL", "A4ISRAELEVIL"],
    },
    "Jewish identity denial": {
        "IHRA": [],
        "Nexus": ["N6IDENTITYDENY"],
        "JDA": [],
    },
}

# no codes, a match says the statement is not necessarily antisemitic
NO = {
    "Criticism of Israel not antisemitic": {
        "IHRA": ["D2DOUBLESTANDARD"],
        "Nexus": ["N13ISRAELCRITICISM"],
        "JDA": ["C13ISRAELEVIDENCE", "C13ISRAELPOLICIES", "C15DOUBLESTANDARD"],
    },
    "Opposition to Zionism not antisemitic": {
        "IHRA": [],
        "Nexus": ["N13ISRAELCRITICISM", "N16OPPOSITION"],
        "JDA": ["C12ZIONCRITICAL"],
    },
    "BDS not antisemitic": {
        "IHRA": [],
        "Nexus": [],
        "JDA": ["C14BDS"],
    },
    "Harsh or disproportionate criticism not antisemitic": {
        "IHRA": [],
        "Nexus": ["N13ISRAELCRITICISM", "N15HARSHCRITICISM", "N17DISPROPORTIONATE"],
        "JDA": ["C15REASONABLE", "C15DOUBLESTANDARD"],
    },
    "Palestinian rights and justice not antisemitic": {
        "IHRA": [],
        "Nexus": [],
        "JDA": ["C11PALESTINIANJUSTICE", "C11PALESTINIANRIGHTS"],
    },
}

# codes in pilot_codebook.py that the map never placed
STANDALONE = ["A2CONTROLBANKS", "A3CARICATURE", "A3STINGY", "A3WEALTH", "C12EQUALRIGHTS", "C12SOLUTIONS", "C13ISRAELCOMPARE", "C13ISRAELDISCRIMINATION", "C13ISRAELINSTITUTIONS", "C13ISRAELNORMS", "C13ISRAELOPT", "C13ISRAELREGION", "D1HATE", "D2ISRAELTARGET", "E1RADICAL", "E2ALLEGATION", "E3COLLECTIVEBLAME", "E8UNIQUEDEMAND", "N14SUPPRESSION", "N16ADVERSEEXPERIENCE", "N16NATIONALISM", "N1HOSTILECONDUCT", "N1NEGATIVEATTITUDE"]
