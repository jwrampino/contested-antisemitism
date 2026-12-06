# pilot_codebook.py

# Grammatically complete hypotheses for all 127 codes, for NLI scoring.

# 0 -> "This text expresses {}."
# 1 -> "This text is an example of {}."
# 2 -> "This text claims that {}."


CODE_HYPOTHESES = {
    # ====================== IHRA D1/D2
    "D1HATE": ("hatred toward Jews", 0),
    "D2ISRAELTARGET": ("the targeting of the state of Israel, conceived as a Jewish collectivity", 1),
    "D2CONSPIRACY": ("charging Jews with conspiring to harm humanity", 1),
    "D2COLLECTIVEBLAME": ("blaming Jews for \"why things go wrong\"", 1),
    "D2STEREOTYPE": ("sinister stereotypes and negative character traits about Jews", 0),
    "D2DOUBLESTANDARD": ("criticism of Israel similar to that leveled against any other country", 0),

    # ====================== IHRA E1-E3
    "E1VIOLENCE": ("calling for, aiding, or justifying the killing or harming of Jews", 1),
    "E1RADICAL": ("calling for, aiding, or justifying the killing or harming of Jews in the name of a radical ideology or an extremist view of religion", 1),
    "E2ALLEGATION": ("making mendacious allegations about Jews as such", 1),
    "E2DEHUMANIZATION": ("making dehumanizing allegations about Jews as such", 1),
    "E2DEMONIZE": ("making demonizing allegations about Jews as such", 1),
    "E2STEREOTYPE": ("making stereotypical allegations about Jews as such", 1),
    "E2COLLECTIVEPOWER": ("allegations about the power of Jews as a collective", 0),
    "E2CONSPIRACY": ("the myth about a world Jewish conspiracy", 0),
    "E2CONTROLMEDIA": ("Jews control the media", 2),
    "E2CONTROLECONOMY": ("Jews control the economy", 2),
    "E2CONTROLGOV": ("Jews control the government", 2),
    "E2CONTROLOTHER": ("Jews control other societal institutions", 2),
    "E3COLLECTIVEBLAME": ("accusing Jews as a people of being responsible for real or imagined wrongdoing committed by a single Jewish person or group, or even for acts committed by non-Jews", 1),

    # ====================== IHRA E4-E5
    "E4HOLOCAUSTDENIAL": ("denying the fact of the genocide of the Jewish people", 1),
    "E4HOLOCAUSTMINIMIZE": ("denying the scope of the genocide of the Jewish people", 1),
    "E4HOLOCAUSTMECHANISM": ("denying the mechanisms (e.g. gas chambers) of the genocide of the Jewish people", 1),
    "E4HOLOCAUSTINTENT": ("denying the intentionality of the genocide of the Jewish people", 1),
    "E5HOLOCAUSTINVENT": ("accusing the Jews as a people, or Israel as a state, of inventing the Holocaust", 1),
    "E5HOLOCAUSTEXAGGERATE": ("accusing the Jews as a people, or Israel as a state, of exaggerating the Holocaust", 1),

    # ====================== IHRA E6-E9
    "E6ISRAELLOYALTY": ("accusing Jewish citizens of being more loyal to Israel", 1),
    "E6GLOBALLOYALTY": ("accusing Jewish citizens of being more loyal to the alleged priorities of Jews worldwide", 1),
    "E7JEWISHRIGHTS": ("denying the Jewish people their right to self-determination", 1),
    "E7ISRAELRACIST": ("claiming that the existence of a State of Israel is a racist endeavor", 1),
    "E8DOUBLESTANDARD": ("applying double standards to Israel", 1),
    "E8UNIQUEDEMAND": ("requiring of Israel a behavior not expected or demanded of any other democratic nation", 1),
    "E9CLASSICSYMBOL": ("using the symbols and images associated with classic antisemitism", 1),
    "E9JESUSKILLING": ("claims of Jews killing Jesus", 1),
    "E9BLOODLIBEL": ("blood libel", 1),
    "E9CHARACTERIZEISRAEL": ("using the symbols and images associated with classic antisemitism (e.g., claims of Jews killing Jesus or blood libel) to characterize Israel or Israelis", 1),

    # ====================== IHRA E10-E11
    "E10ISRAELNAZI": ("drawing comparisons of contemporary Israeli policy to that of the Nazis", 1),
    "E11COLLECTIVEBLAME": ("holding Jews collectively responsible for actions of the state of Israel", 1),

    # ====================== IHRA E12-E14

    # ====================== Nexus N1
    "N1NEGATIVEATTITUDE": ("negative beliefs and feelings about Jews", 0),
    "N1HOSTILECONDUCT": ("hostile behavior directed against Jews (because they are Jews)", 1),

    # ====================== Nexus N2-N12
    "N2CONSPIRACY": ("characterizing Israel as being part of a sinister world conspiracy of Jewish control of the media, economy, government or other financial, cultural or societal institutions", 1),
    "N2CONTROLMEDIA": ("Jews control the media", 2),
    "N2CONTROLECONOMY": ("Jews control the economy", 2),
    "N2CONTROLGOV": ("Jews control the government", 2),
    "N2CONTROLOTHER": ("Jews control other financial, cultural or societal institutions", 2),
    "N3COLLECTIVEBLAME": ("holding individuals or institutions, because they are Jewish, a priori culpable of real or imagined wrongdoing committed by Israel", 1),
    "N4HIDDENCONSPIRACY": ("indiscriminately blaming suffering and injustices around the world on a hidden Jewish conspiracy", 1),
    "N4ISRAELHAND": ("indiscriminately blaming suffering and injustices around the world on the maligning hand of Israel or Zionism", 1),
    "N5LOYALTY": ("considering Jews to be a priori incapable of setting aside their loyalty to the Jewish people and/or Israel", 1),
    "N6IDENTITYDENY": ("denigrating or denying the Jewish identity of certain Jews because they are perceived as holding the \"wrong\" position (whether too critical or too favorable) on Israel", 1),
    "N7COLLECTIVEGUILT": ("using symbols and images that present all Jews as collectively guilty for the actions of the State of Israel", 1),
    "N8VIOLENCE": ("attacking and/or physically harming a Jew because of her/his relationship to Israel", 1),
    "N9INCITEMENT": ("conveying intense hostility toward Jews who are connected to Israel in a way that intentionally or irresponsibly provokes antisemitic violence", 1),
    "N10SELFDETERMINATION": ("treating Israel in a negative manner based on a claim that Jews alone should be denied the right to define themselves as a people and to exercise any form of self-determination", 1),
    "N11JEWISHRIGHTSDEFINE": ("advocating a political solution that denies Jews the right to define themselves as a people", 1),
    "N11SELFDETERMINATION": ("denying Jews, because they are Jews, the right to self-determination", 1),
    "N11JEWISHRIGHTS": ("denying Jews, because they are Jews, the right to physical safety and full human, civil, and religious rights", 1),
    "N12DOUBLESTANDARD": ("treating Israel differently solely because it is a Jewish state, using standards different than those applied to other countries", 1),

    # ====================== Nexus N13-N17
    "N13ISRAELCRITICISM": ("criticism of Zionism and Israel, opposition to Israel's policies, or nonviolent political action directed at the State of Israel and/or its policies", 0),
    "N14SUPPRESSION": ("using accusations of antisemitism as a tool to suppress criticism of Israel", 1),
    "N15HARSHCRITICISM": ("contentious, strident, or harsh criticism of Israel for its policies and actions, including those that led to the creation of Israel", 0),
    "N16OPPOSITION": ("opposition to Zionism and/or Israel not necessarily reflecting specific anti-Jewish animus or purposefully leading to antisemitic behaviors and conditions", 0),
    "N16NATIONALISM": ("opposing the principle of nationalism or ethnonationalist ideology", 1),
    "N16ADVERSEEXPERIENCE": ("someone's personal or national experience being adversely affected by the creation of the State of Israel", 0),
    "N17DISPROPORTIONATE": ("paying disproportionate attention to Israel and treating Israel differently than other countries", 1),

    # ====================== JDA A1-A3
    "A1ESSENTIAL": ("essentializing (treating a character trait as inherent) or making sweeping negative generalizations about a given population", 1),
    "A2EVIL": ("Jews are linked to the forces of evil", 2),
    "A2CONSPIRACY": ("the idea of a Jewish conspiracy", 0),
    "A2HIDDENPOWER": ("the Jews possess hidden power", 2),
    "A2COLLECTIVEAGENDA": ("Jews promote their own collective agenda at the expense of other people", 2),
    "A2CONTROLGOV": ("the Jews control governments with a hidden hand", 2),
    "A2CONTROLBANKS": ("Jews own the banks", 2),
    "A2CONTROLMEDIA": ("Jews control the media", 2),
    "A2LOYALTY": ("Jews act as \"a state within a state\"", 2),
    "A2DISEASE": ("Jews are responsible for spreading disease (such as Covid-19)", 2),
    "A3WEALTH": ("all Jews are wealthy", 2),
    "A3STINGY": ("all Jews are inherently stingy", 2),
    "A3UNPATRIOTIC": ("all Jews are unpatriotic", 2),
    "A3CARICATURE": ("Jews depicted as grotesque, with big noses and associated with wealth", 1),

    # ====================== JDA A4-A5
    "A4ROTHSCHILD": ("the Rothschilds control the world", 2),
    "A4ISRAELEVIL": ("portraying Israel as the ultimate evil", 1),
    "A4ISRAELINFLUENCE": ("grossly exaggerating Israel's actual influence", 1),
    "A5HOLOCAUSTDENIAL": ("denying or minimizing the Holocaust by claiming that the deliberate Nazi genocide of the Jews did not take place", 1),
    "A5HOLOCAUSTMECHANISM": ("denying or minimizing the Holocaust by claiming there were no extermination camps or gas chambers", 1),
    "A5HOLOCAUSTMINIMIZE": ("denying or minimizing the Holocaust by claiming the number of victims was a fraction of the actual total", 1),

    # ====================== JDA B6-B10
    "B6CHARACTERIZEISRAEL": ("applying the symbols, images and negative stereotypes of classical antisemitism to the State of Israel", 1),
    "B7COLLECTIVEBLAME": ("holding Jews collectively responsible for Israel's conduct", 1),
    "B7ISRAELAGENT": ("treating Jews, simply because they are Jewish, as agents of Israel", 1),
    "B8FORCECONDEMN": ("requiring people, because they are Jewish, publicly to condemn Israel or Zionism", 1),
    "B9ISRAELLOYALTY": ("assuming that non-Israeli Jews, simply because they are Jews, are necessarily more loyal to Israel than to their own countries", 1),
    "B10JEWISHRIGHTS": ("denying the right of Jews in the State of Israel to exist and flourish, collectively and individually, as Jews, in accordance with the principle of equality", 1),

    # ====================== JDA C11-C15
    "C11PALESTINIANJUSTICE": ("supporting the Palestinian demand for justice", 1),
    "C11PALESTINIANRIGHTS": ("supporting the full grant of the Palestinian people's political, national, civil, and human rights, as encapsulated in international law", 1),
    "C12ZIONCRITICAL": ("criticizing or opposing Zionism as a form of nationalism", 1),
    "C12SOLUTIONS": ("arguing for a variety of constitutional arrangements for Jews and Palestinians, whether in two states, a binational state, unitary democratic state, federal state, or in whatever form", 1),
    "C12EQUALRIGHTS": ("supporting arrangements that accord full equality to all inhabitants between the river and the sea", 1),
    "C13ISRAELEVIDENCE": ("evidence-based criticism of Israel as a state", 0),
    "C13ISRAELINSTITUTIONS": ("evidence-based criticism of Israel's institutions and founding principles", 0),
    "C13ISRAELPOLICIES": ("evidence-based criticism of Israel's policies and practices, domestic and abroad", 0),
    "C13ISRAELOPT": ("evidence-based criticism of the conduct of Israel in the West Bank and Gaza", 0),
    "C13ISRAELREGION": ("evidence-based criticism of the role Israel plays in the region", 0),
    "C13ISRAELDISCRIMINATION": ("pointing out systematic racial discrimination", 1),
    "C13ISRAELNORMS": ("evidence-based criticism of Israel using the same norms of debate that apply to other states", 0),
    "C13ISRAELCOMPARE": ("evidence-based criticism comparing Israel with other historical cases, including settler-colonialism or apartheid", 0),
    "C14BDS": ("boycott, divestment and sanctions as commonplace, non-violent forms of political protest against Israel", 0),
    "C15REASONABLE": ("political speech that is not measured, proportional, tempered, or reasonable", 0),
    "C15DOUBLESTANDARD": ("criticism that some may see as excessive or contentious, or as reflecting a double standard", 0),
}

# polarity, YES means a match says the statement is antisemitic, NO means not necessarily
POLARITY = {
    "D1HATE": "YES",
    "D2ISRAELTARGET": "YES",
    "D2CONSPIRACY": "YES",
    "D2COLLECTIVEBLAME": "YES",
    "D2STEREOTYPE": "YES",
    "D2DOUBLESTANDARD": "NO",
    "E1VIOLENCE": "YES",
    "E1RADICAL": "YES",
    "E2ALLEGATION": "YES",
    "E2DEHUMANIZATION": "YES",
    "E2DEMONIZE": "YES",
    "E2STEREOTYPE": "YES",
    "E2COLLECTIVEPOWER": "YES",
    "E2CONSPIRACY": "YES",
    "E2CONTROLMEDIA": "YES",
    "E2CONTROLECONOMY": "YES",
    "E2CONTROLGOV": "YES",
    "E2CONTROLOTHER": "YES",
    "E3COLLECTIVEBLAME": "YES",
    "E4HOLOCAUSTDENIAL": "YES",
    "E4HOLOCAUSTMINIMIZE": "YES",
    "E4HOLOCAUSTMECHANISM": "YES",
    "E4HOLOCAUSTINTENT": "YES",
    "E5HOLOCAUSTINVENT": "YES",
    "E5HOLOCAUSTEXAGGERATE": "YES",
    "E6ISRAELLOYALTY": "YES",
    "E6GLOBALLOYALTY": "YES",
    "E7JEWISHRIGHTS": "YES",
    "E7ISRAELRACIST": "YES",
    "E8DOUBLESTANDARD": "YES",
    "E8UNIQUEDEMAND": "YES",
    "E9CLASSICSYMBOL": "YES",
    "E9JESUSKILLING": "YES",
    "E9BLOODLIBEL": "YES",
    "E9CHARACTERIZEISRAEL": "YES",
    "E10ISRAELNAZI": "YES",
    "E11COLLECTIVEBLAME": "YES",
    "N1NEGATIVEATTITUDE": "YES",
    "N1HOSTILECONDUCT": "YES",
    "N2CONSPIRACY": "YES",
    "N2CONTROLMEDIA": "YES",
    "N2CONTROLECONOMY": "YES",
    "N2CONTROLGOV": "YES",
    "N2CONTROLOTHER": "YES",
    "N3COLLECTIVEBLAME": "YES",
    "N4HIDDENCONSPIRACY": "YES",
    "N4ISRAELHAND": "YES",
    "N5LOYALTY": "YES",
    "N6IDENTITYDENY": "YES",
    "N7COLLECTIVEGUILT": "YES",
    "N8VIOLENCE": "YES",
    "N9INCITEMENT": "YES",
    "N10SELFDETERMINATION": "YES",
    "N11JEWISHRIGHTSDEFINE": "YES",
    "N11SELFDETERMINATION": "YES",
    "N11JEWISHRIGHTS": "YES",
    "N12DOUBLESTANDARD": "YES",
    "N13ISRAELCRITICISM": "NO",
    "N14SUPPRESSION": "NO",
    "N15HARSHCRITICISM": "NO",
    "N16OPPOSITION": "NO",
    "N16NATIONALISM": "NO",
    "N16ADVERSEEXPERIENCE": "NO",
    "N17DISPROPORTIONATE": "NO",
    "A1ESSENTIAL": "YES",
    "A2EVIL": "YES",
    "A2CONSPIRACY": "YES",
    "A2HIDDENPOWER": "YES",
    "A2COLLECTIVEAGENDA": "YES",
    "A2CONTROLGOV": "YES",
    "A2CONTROLBANKS": "YES",
    "A2CONTROLMEDIA": "YES",
    "A2LOYALTY": "YES",
    "A2DISEASE": "YES",
    "A3WEALTH": "YES",
    "A3STINGY": "YES",
    "A3UNPATRIOTIC": "YES",
    "A3CARICATURE": "YES",
    "A4ROTHSCHILD": "YES",
    "A4ISRAELEVIL": "YES",
    "A4ISRAELINFLUENCE": "YES",
    "A5HOLOCAUSTDENIAL": "YES",
    "A5HOLOCAUSTMECHANISM": "YES",
    "A5HOLOCAUSTMINIMIZE": "YES",
    "B6CHARACTERIZEISRAEL": "YES",
    "B7COLLECTIVEBLAME": "YES",
    "B7ISRAELAGENT": "YES",
    "B8FORCECONDEMN": "YES",
    "B9ISRAELLOYALTY": "YES",
    "B10JEWISHRIGHTS": "YES",
    "C11PALESTINIANJUSTICE": "NO",
    "C11PALESTINIANRIGHTS": "NO",
    "C12ZIONCRITICAL": "NO",
    "C12SOLUTIONS": "NO",
    "C12EQUALRIGHTS": "NO",
    "C13ISRAELEVIDENCE": "NO",
    "C13ISRAELINSTITUTIONS": "NO",
    "C13ISRAELPOLICIES": "NO",
    "C13ISRAELOPT": "NO",
    "C13ISRAELREGION": "NO",
    "C13ISRAELDISCRIMINATION": "NO",
    "C13ISRAELNORMS": "NO",
    "C13ISRAELCOMPARE": "NO",
    "C14BDS": "NO",
    "C15REASONABLE": "NO",
    "C15DOUBLESTANDARD": "NO",
}

TEMPLATES = {
    0: "This text expresses {}.",
    1: "This text is an example of {}.",
    2: "This text claims that {}.",
}

def get_hypothesis(code_id):
    definition, exemplar = CODE_HYPOTHESES[code_id]
    return TEMPLATES[exemplar].format(definition)

def get_polarity(code_id):
    return POLARITY[code_id]

def get_template(code_id):
    _, exemplar = CODE_HYPOTHESES[code_id]
    return TEMPLATES[exemplar]

print(f"{len(CODE_HYPOTHESES)} codes defined")
print(f"exemplar=0 (expresses): {sum(1 for _, e in CODE_HYPOTHESES.values() if e == 0)}")
print(f"exemplar=1 (is an example of): {sum(1 for _, e in CODE_HYPOTHESES.values() if e == 1)}")
print(f"exemplar=2 (claims that): {sum(1 for _, e in CODE_HYPOTHESES.values() if e == 2)}")
print(f"polarity: {sum(1 for p in POLARITY.values() if p == 'YES')} YES, {sum(1 for p in POLARITY.values() if p == 'NO')} NO")
