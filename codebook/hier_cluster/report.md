# Hierarchical clustering of sentences, stability report

83 sentences (jda 35, nexus 28, ihra 20). Clustering ignores the framework label.
Stability is the mean adjusted Rand index between the full clustering and clustering of 100 random 80% subsamples, at the same number of clusters.
Results with more than 50% of sentences in singletons or a cluster above 40% of sentences are excluded.

| rank | model | linkage | w | scope | k | mean ARI | sd | clusters | cross-framework clusters | sentences in them |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | all-mpnet-base-v2 | single | 0.2 | item | 32 | 0.811 | 0.074 | 32 | 3 | 63% |
| 2 | all-mpnet-base-v2 | average | 0.2 | item | 24 | 0.797 | 0.099 | 24 | 5 | 73% |
| 3 | all-mpnet-base-v2 | average | 0.1 | list | 24 | 0.794 | 0.104 | 24 | 5 | 73% |
| 4 | all-mpnet-base-v2 | average | 0.1 | item | 24 | 0.789 | 0.098 | 24 | 5 | 73% |
| 5 | all-mpnet-base-v2 | average | 0.0 | none | 24 | 0.783 | 0.112 | 24 | 5 | 73% |
| 6 | all-mpnet-base-v2 | average | 0.2 | list | 32 | 0.782 | 0.084 | 32 | 6 | 64% |
| 7 | all-mpnet-base-v2 | average | 0.2 | list | 24 | 0.779 | 0.111 | 24 | 5 | 73% |
| 8 | all-mpnet-base-v2 | average | 0.3 | list | 24 | 0.777 | 0.093 | 24 | 7 | 77% |
| 9 | all-mpnet-base-v2 | average | 0.5 | item | 32 | 0.774 | 0.092 | 32 | 8 | 60% |
| 10 | all-mpnet-base-v2 | single | 0.5 | item | 32 | 0.767 | 0.097 | 32 | 3 | 55% |

## Result 1: all-mpnet-base-v2|single|w0.2|item|k32

### Cluster 5 (n=30, pair stability 0.67, ihra+jda+nexus)
- [ihra para] Antisemitism is a certain perception of Jews, which may be expressed as hatred toward Jews.
- [ihra para] Rhetorical and physical manifestations of antisemitism are directed toward Jewish or non-Jewish individuals and/or their property, toward Jewish community institutions and religious facilities.
- [ihra para] Manifestations might include the targeting of the state of Israel, conceived as a Jewish collectivity.
- [ihra para] However, criticism of Israel similar to that leveled against any other country cannot be regarded as antisemitic.
- [ihra para] Antisemitic discrimination is the denial to Jews of opportunities or services available to others and is illegal in many countries.
- [nexus para] Antisemitism consists of anti-Jewish beliefs, attitudes, actions or systemic conditions.
- [nexus para] As an embodiment of collective Jewish organization and action, Israel is a magnet for and a target of antisemitic behavior.
- [nexus para] Thus, it is important for Jews and their allies to understand what is and what is not antisemitic in relation to Israel.
- [nexus 2] Whether speech or conduct about Zionism and Israel is antisemitic should be based on the standards for speech or conduct that apply to antisemitic behavior in general.
- [nexus 3] It is antisemitic to promote myths, stereotypes or attitudes about Zionism and/or Israel that derive from and/or reinforce antisemitic accusations and tropes.
- [nexus 5] It is antisemitic to attack and/or physically harm a Jew because of her/his relationship to Israel.
- [nexus 6] It is antisemitic to convey intense hostility toward Jews who are connected to Israel in a way that intentionally or irresponsibly (acting with disregard to potential violent consequences) provokes antisemitic violence.
- [nexus 7] It is antisemitic to treat Israel in a negative manner based on a claim that Jews alone should be denied the right to define themselves as a people and/or to exercise any form of self-determination.
- [nexus 8] It is antisemitic to advocate a political solution that denies Jews the right to define themselves as a people, thereby denying them — because they are Jews — the right to self-determination and/or to deny them the right to physical safety and full human, civil, and religious rights.
- [nexus 9] It is antisemitic to treat Israel differently solely because it is a Jewish state, using standards different than those applied to other countries.
- [nexus 1] As a general rule, criticism of Zionism and Israel, opposition to Israel’s policies, or nonviolent political action directed at the State of Israel and/or its policies should not, as such, be deemed antisemitic.
- [nexus 3] Even contentious, strident, or harsh criticism of Israel for its policies and actions, including those that led to the creation of Israel, is not per se illegitimate or antisemitic.
- [nexus 4] Opposition to Zionism and/or Israel does not necessarily reflect specific anti-Jewish animus nor purposefully lead to antisemitic behaviors and conditions.
- [nexus 4] These motivations or attitudes toward Israel and/or Zionism do not necessarily constitute antisemitic behavior.
- [nexus 5] Paying disproportionate attention to Israel and treating Israel differently than other countries is not prima facie proof of antisemitism.
- [jda para] Antisemitism is discrimination, prejudice, hostility or violence against Jews as Jews (or Jewish institutions as Jewish).
- [jda 1] What is true of racism in general is true of antisemitism in particular.
- [jda 3] Antisemitism can be manifested in words, visual images, and deeds.
- [jda 3] Examples of antisemitic deeds are: assaulting someone because she or he is Jewish, attacking a synagogue, daubing swastikas on Jewish graves, or refusing to hire or promote people because they are Jewish.
- [jda 4] Antisemitism can be direct or indirect, explicit or coded.
- [jda 6] Applying the symbols, images, and negative stereotypes of classical antisemitism (see guidelines 2 and 3) to the State of Israel.
- [jda 13] It is not antisemitic to point out systematic racial discrimination.
- [jda 14] In the Israeli case they are not, in and of themselves, antisemitic.
- [jda 15] Criticism that some may see as excessive or contentious, or as reflecting a “double standard”, is not, in and of itself, antisemitic.
- [jda 15] In general, the line between antisemitic and non-antisemitic speech is different from the line between unreasonable and reasonable speech.

### Cluster 4 (n=17, pair stability 0.91, ihra+jda+nexus)
- [ihra b1] Calling for, aiding, or justifying the killing or harming of Jews in the name of a radical ideology or an extremist view of religion.
- [ihra b2] Making mendacious, dehumanizing, demonizing, or stereotypical allegations about Jews as such or the power of Jews as collective — such as, especially but not exclusively, the myth about a world Jewish conspiracy or of Jews controlling the media, economy, government or other societal institutions.
- [ihra b3] Accusing Jews as a people of being responsible for real or imagined wrongdoing committed by a single Jewish person or group, or even for acts committed by non-Jews.
- [ihra b4] Denying the fact, scope, mechanisms (e.g. gas chambers) or intentionality of the genocide of the Jewish people at the hands of National Socialist Germany and its supporters and accomplices during World War II (the Holocaust).
- [ihra b5] Accusing the Jews as a people, or Israel as a state, of inventing or exaggerating the Holocaust.
- [ihra b6] Accusing Jewish citizens of being more loyal to Israel, or to the alleged priorities of Jews worldwide, than to the interests of their own nations.
- [ihra b7] Denying the Jewish people their right to self-determination, e.g., by claiming that the existence of a State of Israel is a racist endeavor.
- [ihra b9] Using the symbols and images associated with classic antisemitism (e.g., claims of Jews killing Jesus or blood libel) to characterize Israel or Israelis.
- [ihra b11] Holding Jews collectively responsible for actions of the state of Israel.
- [nexus 3a] Characterizing Israel as being part of a sinister world conspiracy of Jewish control of the media, economy, government or other financial, cultural or societal institutions.
- [nexus 3b] Indiscriminately blaming suffering and injustices around the world on a hidden Jewish conspiracy or of being the maligning hand of Israel or Zionism.
- [nexus 3c] Holding individuals or institutions, because they are Jewish and a priori culpable of real or imagined wrongdoing committed by Israel.
- [nexus 3d] Considering Jews to be a priori incapable of setting aside their loyalty to the Jewish people and/or Israel.
- [nexus 3e] Denigrating or denying the Jewish identity of certain Jews because they are perceived as holding the “wrong” position (whether too critical or too favorable) on Israel.
- [jda 7] Holding Jews collectively responsible for Israel’s conduct or treating Jews, simply because they are Jewish, as agents of Israel.
- [jda 8] Requiring people, because they are Jewish, publicly to condemn Israel or Zionism (for example, at a political meeting).
- [jda 10] Denying the right of Jews in the State of Israel to exist and flourish, collectively and individually, as Jews, in accordance with the principle of equality.

### Cluster 1 (n=5, pair stability 0.38, ihra+jda)
- [ihra para] Antisemitism frequently charges Jews with conspiring to harm humanity, and it is often used to blame Jews for “why things go wrong.”
- [jda 2] What is particular in classic antisemitism is the idea that Jews are linked to the forces of evil.
- [jda 2] This stands at the core of many anti-Jewish fantasies, such as the idea of a Jewish conspiracy in which “the Jews” possess hidden power that they use to promote their own collective agenda at the expense of other people.
- [jda 2] This linkage between Jews and evil continues in the present: in the fantasy that “the Jews” control governments with a “hidden hand”, that they own the banks, control the media, act as “a state within a state”, and are responsible for spreading disease (such as Covid-19).
- [jda 4] Similarly, portraying Israel as the ultimate evil or grossly exaggerating its actual influence can be a coded way of racializing and stigmatizing Jews.

### Cluster 2 (n=2, pair stability 1.00, ihra)
- [ihra para] Antisemitic acts are criminal when they are so defined by law (for example, denial of the Holocaust or distribution of antisemitic materials in some countries).
- [ihra para] Criminal acts are antisemitic when the targets of attacks, whether they are people or property – such as buildings, schools, places of worship and cemeteries – are selected because they are, or are perceived to be, Jewish or linked to Jews.

### Cluster 3 (n=2, pair stability 1.00, nexus)
- [nexus 2] Using accusations of antisemitism as a tool to suppress criticism of Israel is dangerous on many levels.
- [nexus 2] It distracts attention from bona fide antisemitism, infringes on the principle of freedom of expression, and militates against constructive dialogue and debate among people with differing opinions.

### Cluster 6 (n=1, pair stability n/a, jda)
- [jda 3] Examples of antisemitic words include utterances that all Jews are wealthy, inherently stingy, or unpatriotic.

### Cluster 7 (n=1, pair stability n/a, nexus)
- [nexus para] It includes negative beliefs and feelings about Jews, hostile behavior directed against Jews (because they are Jews), and conditions that discriminate against Jews and significantly impede their ability to participate as equals in political, religious, cultural, economic, or social life.

### Cluster 8 (n=1, pair stability n/a, jda)
- [jda 13] Thus, even if contentious, it is not antisemitic, in and of itself, to compare Israel with other historical cases, including settler-colonialism or apartheid.

### Cluster 9 (n=1, pair stability n/a, jda)
- [jda 5] Denying or minimizing the Holocaust by claiming that the deliberate Nazi genocide of the Jews did not take place, or that there were no extermination camps or gas chambers, or that the number of victims was a fraction of the actual total, is antisemitic.

### Cluster 10 (n=1, pair stability n/a, jda)
- [jda 12] Criticizing or opposing Zionism as a form of nationalism, or arguing for a variety of constitutional arrangements for Jews and Palestinians in the area between the Jordan River and the Mediterranean.

### Cluster 11 (n=1, pair stability n/a, nexus)
- [nexus 4] It is antisemitic to use symbols and images that present all Jews as collectively guilty for the actions of the State of Israel.

### Cluster 12 (n=1, pair stability n/a, nexus)
- [nexus 1] All claims of antisemitism made by Jews, like all claims of discrimination and oppression in general, should be given serious attention.

### Cluster 13 (n=1, pair stability n/a, jda)
- [jda 12] It is not antisemitic to support arrangements that accord full equality to all inhabitants “between the river and the sea”, whether in two states, a binational state, unitary democratic state, federal state, or in whatever form.

### Cluster 14 (n=1, pair stability n/a, jda)
- [jda 4] For example, “the Rothschilds control the world” is a coded statement about the alleged power of “the Jews” over banks and international finance.

### Cluster 15 (n=1, pair stability n/a, jda)
- [jda 3] In antisemitic caricatures, Jews are often depicted as grotesque, with big noses and associated with wealth.

### Cluster 16 (n=1, pair stability n/a, ihra)
- [ihra b10] Drawing comparisons of contemporary Israeli policy to that of the Nazis.

### Cluster 17 (n=1, pair stability n/a, jda)
- [jda 11] Supporting the Palestinian demand for justice and the full grant of their political, national, civil, and human rights, as encapsulated in international law.

### Cluster 18 (n=1, pair stability n/a, jda)
- [jda 13] In general, the same norms of debate that apply to other states and to other conflicts over national self-determination apply in the case of Israel and Palestine.

### Cluster 19 (n=1, pair stability n/a, nexus)
- [nexus 4] Similarly, someone’s personal or national experience may have been adversely affected by the creation of the State of Israel.

### Cluster 20 (n=1, pair stability n/a, jda)
- [jda 13] Evidence-based criticism of Israel as a state.

### Cluster 21 (n=1, pair stability n/a, nexus)
- [nexus 4] For example, someone might oppose the principle of nationalism or ethnonationalist ideology.

### Cluster 22 (n=1, pair stability n/a, jda)
- [jda 13] It also includes its policies and practices, domestic and abroad, such as the conduct of Israel in the West Bank and Gaza, the role Israel plays in the region, or any other way in which, as a state, it influences events in the world.

### Cluster 23 (n=1, pair stability n/a, jda)
- [jda 1] It is racist to essentialize (treat a character trait as inherent) or to make sweeping negative generalizations about a given population.

### Cluster 24 (n=1, pair stability n/a, nexus)
- [nexus 5] (There are numerous reasons for devoting special attention to Israel and treating Israel differently, e.g., some people care about Israel more; others may pay more attention because Israel has a special relationship with the United States and receives $4 billion in American aid).

### Cluster 25 (n=1, pair stability n/a, ihra)
- [ihra para] It is expressed in speech, writing, visual forms and action, and employs sinister stereotypes and negative character traits.

### Cluster 26 (n=1, pair stability n/a, ihra)
- [ihra b8] Applying double standards by requiring of it a behavior not expected or demanded of any other democratic nation.

### Cluster 27 (n=1, pair stability n/a, jda)
- [jda 13] This includes its institutions and founding principles.

### Cluster 28 (n=1, pair stability n/a, jda)
- [jda 15] Political speech does not have to be measured, proportional, tempered, or reasonable to be protected under article 19 of the Universal Declaration of Human Rights or article 10 of the European Convention on Human Rights and other human rights instruments.

### Cluster 29 (n=1, pair stability n/a, jda)
- [jda 9] Assuming that non-Israeli Jews, simply because they are Jews, are necessarily more loyal to Israel than to their own countries.

### Cluster 30 (n=1, pair stability n/a, jda)
- [jda 2] All these features can be instrumentalized by different (and even antagonistic) political causes.

### Cluster 31 (n=1, pair stability n/a, jda)
- [jda 14] Boycott, divestment, and sanctions are commonplace, non-violent forms of political protest against states.

### Cluster 32 (n=1, pair stability n/a, jda)
- [jda 4] In many cases, identifying coded speech is a matter of context and judgement, taking account of these guidelines.

## Result 2: all-mpnet-base-v2|average|w0.2|item|k24

### Cluster 12 (n=21, pair stability 0.70, ihra+jda+nexus)
- [ihra para] Antisemitism is a certain perception of Jews, which may be expressed as hatred toward Jews.
- [ihra para] Rhetorical and physical manifestations of antisemitism are directed toward Jewish or non-Jewish individuals and/or their property, toward Jewish community institutions and religious facilities.
- [ihra para] Antisemitic acts are criminal when they are so defined by law (for example, denial of the Holocaust or distribution of antisemitic materials in some countries).
- [ihra para] Criminal acts are antisemitic when the targets of attacks, whether they are people or property – such as buildings, schools, places of worship and cemeteries – are selected because they are, or are perceived to be, Jewish or linked to Jews.
- [ihra para] Antisemitic discrimination is the denial to Jews of opportunities or services available to others and is illegal in many countries.
- [nexus para] Antisemitism consists of anti-Jewish beliefs, attitudes, actions or systemic conditions.
- [nexus 3] It is antisemitic to promote myths, stereotypes or attitudes about Zionism and/or Israel that derive from and/or reinforce antisemitic accusations and tropes.
- [nexus 4] It is antisemitic to use symbols and images that present all Jews as collectively guilty for the actions of the State of Israel.
- [nexus 5] It is antisemitic to attack and/or physically harm a Jew because of her/his relationship to Israel.
- [nexus 6] It is antisemitic to convey intense hostility toward Jews who are connected to Israel in a way that intentionally or irresponsibly (acting with disregard to potential violent consequences) provokes antisemitic violence.
- [nexus 7] It is antisemitic to treat Israel in a negative manner based on a claim that Jews alone should be denied the right to define themselves as a people and/or to exercise any form of self-determination.
- [nexus 8] It is antisemitic to advocate a political solution that denies Jews the right to define themselves as a people, thereby denying them — because they are Jews — the right to self-determination and/or to deny them the right to physical safety and full human, civil, and religious rights.
- [nexus 9] It is antisemitic to treat Israel differently solely because it is a Jewish state, using standards different than those applied to other countries.
- [nexus 1] As a general rule, criticism of Zionism and Israel, opposition to Israel’s policies, or nonviolent political action directed at the State of Israel and/or its policies should not, as such, be deemed antisemitic.
- [jda para] Antisemitism is discrimination, prejudice, hostility or violence against Jews as Jews (or Jewish institutions as Jewish).
- [jda 3] Antisemitism can be manifested in words, visual images, and deeds.
- [jda 3] Examples of antisemitic words include utterances that all Jews are wealthy, inherently stingy, or unpatriotic.
- [jda 3] Examples of antisemitic deeds are: assaulting someone because she or he is Jewish, attacking a synagogue, daubing swastikas on Jewish graves, or refusing to hire or promote people because they are Jewish.
- [jda 4] Antisemitism can be direct or indirect, explicit or coded.
- [jda 5] Denying or minimizing the Holocaust by claiming that the deliberate Nazi genocide of the Jews did not take place, or that there were no extermination camps or gas chambers, or that the number of victims was a fraction of the actual total, is antisemitic.
- [jda 6] Applying the symbols, images, and negative stereotypes of classical antisemitism (see guidelines 2 and 3) to the State of Israel.

### Cluster 8 (n=18, pair stability 0.86, ihra+jda+nexus)
- [ihra b1] Calling for, aiding, or justifying the killing or harming of Jews in the name of a radical ideology or an extremist view of religion.
- [ihra b2] Making mendacious, dehumanizing, demonizing, or stereotypical allegations about Jews as such or the power of Jews as collective — such as, especially but not exclusively, the myth about a world Jewish conspiracy or of Jews controlling the media, economy, government or other societal institutions.
- [ihra b3] Accusing Jews as a people of being responsible for real or imagined wrongdoing committed by a single Jewish person or group, or even for acts committed by non-Jews.
- [ihra b4] Denying the fact, scope, mechanisms (e.g. gas chambers) or intentionality of the genocide of the Jewish people at the hands of National Socialist Germany and its supporters and accomplices during World War II (the Holocaust).
- [ihra b5] Accusing the Jews as a people, or Israel as a state, of inventing or exaggerating the Holocaust.
- [ihra b6] Accusing Jewish citizens of being more loyal to Israel, or to the alleged priorities of Jews worldwide, than to the interests of their own nations.
- [ihra b7] Denying the Jewish people their right to self-determination, e.g., by claiming that the existence of a State of Israel is a racist endeavor.
- [ihra b9] Using the symbols and images associated with classic antisemitism (e.g., claims of Jews killing Jesus or blood libel) to characterize Israel or Israelis.
- [ihra b11] Holding Jews collectively responsible for actions of the state of Israel.
- [nexus para] It includes negative beliefs and feelings about Jews, hostile behavior directed against Jews (because they are Jews), and conditions that discriminate against Jews and significantly impede their ability to participate as equals in political, religious, cultural, economic, or social life.
- [nexus 3a] Characterizing Israel as being part of a sinister world conspiracy of Jewish control of the media, economy, government or other financial, cultural or societal institutions.
- [nexus 3b] Indiscriminately blaming suffering and injustices around the world on a hidden Jewish conspiracy or of being the maligning hand of Israel or Zionism.
- [nexus 3c] Holding individuals or institutions, because they are Jewish and a priori culpable of real or imagined wrongdoing committed by Israel.
- [nexus 3d] Considering Jews to be a priori incapable of setting aside their loyalty to the Jewish people and/or Israel.
- [nexus 3e] Denigrating or denying the Jewish identity of certain Jews because they are perceived as holding the “wrong” position (whether too critical or too favorable) on Israel.
- [jda 7] Holding Jews collectively responsible for Israel’s conduct or treating Jews, simply because they are Jewish, as agents of Israel.
- [jda 8] Requiring people, because they are Jewish, publicly to condemn Israel or Zionism (for example, at a political meeting).
- [jda 10] Denying the right of Jews in the State of Israel to exist and flourish, collectively and individually, as Jews, in accordance with the principle of equality.

### Cluster 11 (n=12, pair stability 0.88, ihra+jda+nexus)
- [ihra para] However, criticism of Israel similar to that leveled against any other country cannot be regarded as antisemitic.
- [nexus 2] Whether speech or conduct about Zionism and Israel is antisemitic should be based on the standards for speech or conduct that apply to antisemitic behavior in general.
- [nexus 3] Even contentious, strident, or harsh criticism of Israel for its policies and actions, including those that led to the creation of Israel, is not per se illegitimate or antisemitic.
- [nexus 4] Opposition to Zionism and/or Israel does not necessarily reflect specific anti-Jewish animus nor purposefully lead to antisemitic behaviors and conditions.
- [nexus 4] These motivations or attitudes toward Israel and/or Zionism do not necessarily constitute antisemitic behavior.
- [nexus 5] Paying disproportionate attention to Israel and treating Israel differently than other countries is not prima facie proof of antisemitism.
- [jda 1] What is true of racism in general is true of antisemitism in particular.
- [jda 13] It is not antisemitic to point out systematic racial discrimination.
- [jda 13] Thus, even if contentious, it is not antisemitic, in and of itself, to compare Israel with other historical cases, including settler-colonialism or apartheid.
- [jda 14] In the Israeli case they are not, in and of themselves, antisemitic.
- [jda 15] Criticism that some may see as excessive or contentious, or as reflecting a “double standard”, is not, in and of itself, antisemitic.
- [jda 15] In general, the line between antisemitic and non-antisemitic speech is different from the line between unreasonable and reasonable speech.

### Cluster 9 (n=8, pair stability 0.58, ihra+jda+nexus)
- [ihra para] Manifestations might include the targeting of the state of Israel, conceived as a Jewish collectivity.
- [ihra para] Antisemitism frequently charges Jews with conspiring to harm humanity, and it is often used to blame Jews for “why things go wrong.”
- [nexus para] As an embodiment of collective Jewish organization and action, Israel is a magnet for and a target of antisemitic behavior.
- [nexus para] Thus, it is important for Jews and their allies to understand what is and what is not antisemitic in relation to Israel.
- [jda 2] What is particular in classic antisemitism is the idea that Jews are linked to the forces of evil.
- [jda 2] This stands at the core of many anti-Jewish fantasies, such as the idea of a Jewish conspiracy in which “the Jews” possess hidden power that they use to promote their own collective agenda at the expense of other people.
- [jda 2] This linkage between Jews and evil continues in the present: in the fantasy that “the Jews” control governments with a “hidden hand”, that they own the banks, control the media, act as “a state within a state”, and are responsible for spreading disease (such as Covid-19).
- [jda 4] Similarly, portraying Israel as the ultimate evil or grossly exaggerating its actual influence can be a coded way of racializing and stigmatizing Jews.

### Cluster 10 (n=3, pair stability 0.45, nexus)
- [nexus 1] All claims of antisemitism made by Jews, like all claims of discrimination and oppression in general, should be given serious attention.
- [nexus 2] Using accusations of antisemitism as a tool to suppress criticism of Israel is dangerous on many levels.
- [nexus 2] It distracts attention from bona fide antisemitism, infringes on the principle of freedom of expression, and militates against constructive dialogue and debate among people with differing opinions.

### Cluster 14 (n=2, pair stability 0.10, ihra+jda)
- [ihra b10] Drawing comparisons of contemporary Israeli policy to that of the Nazis.
- [jda 13] Evidence-based criticism of Israel as a state.

### Cluster 15 (n=2, pair stability 0.93, jda)
- [jda 11] Supporting the Palestinian demand for justice and the full grant of their political, national, civil, and human rights, as encapsulated in international law.
- [jda 12] Criticizing or opposing Zionism as a form of nationalism, or arguing for a variety of constitutional arrangements for Jews and Palestinians in the area between the Jordan River and the Mediterranean.

### Cluster 1 (n=1, pair stability n/a, nexus)
- [nexus 5] (There are numerous reasons for devoting special attention to Israel and treating Israel differently, e.g., some people care about Israel more; others may pay more attention because Israel has a special relationship with the United States and receives $4 billion in American aid).

### Cluster 2 (n=1, pair stability n/a, jda)
- [jda 9] Assuming that non-Israeli Jews, simply because they are Jews, are necessarily more loyal to Israel than to their own countries.

### Cluster 3 (n=1, pair stability n/a, nexus)
- [nexus 4] For example, someone might oppose the principle of nationalism or ethnonationalist ideology.

### Cluster 4 (n=1, pair stability n/a, jda)
- [jda 1] It is racist to essentialize (treat a character trait as inherent) or to make sweeping negative generalizations about a given population.

### Cluster 5 (n=1, pair stability n/a, ihra)
- [ihra para] It is expressed in speech, writing, visual forms and action, and employs sinister stereotypes and negative character traits.

### Cluster 6 (n=1, pair stability n/a, jda)
- [jda 3] In antisemitic caricatures, Jews are often depicted as grotesque, with big noses and associated with wealth.

### Cluster 7 (n=1, pair stability n/a, jda)
- [jda 4] For example, “the Rothschilds control the world” is a coded statement about the alleged power of “the Jews” over banks and international finance.

### Cluster 13 (n=1, pair stability n/a, jda)
- [jda 12] It is not antisemitic to support arrangements that accord full equality to all inhabitants “between the river and the sea”, whether in two states, a binational state, unitary democratic state, federal state, or in whatever form.

### Cluster 16 (n=1, pair stability n/a, jda)
- [jda 13] It also includes its policies and practices, domestic and abroad, such as the conduct of Israel in the West Bank and Gaza, the role Israel plays in the region, or any other way in which, as a state, it influences events in the world.

### Cluster 17 (n=1, pair stability n/a, nexus)
- [nexus 4] Similarly, someone’s personal or national experience may have been adversely affected by the creation of the State of Israel.

### Cluster 18 (n=1, pair stability n/a, jda)
- [jda 13] In general, the same norms of debate that apply to other states and to other conflicts over national self-determination apply in the case of Israel and Palestine.

### Cluster 19 (n=1, pair stability n/a, ihra)
- [ihra b8] Applying double standards by requiring of it a behavior not expected or demanded of any other democratic nation.

### Cluster 20 (n=1, pair stability n/a, jda)
- [jda 14] Boycott, divestment, and sanctions are commonplace, non-violent forms of political protest against states.

### Cluster 21 (n=1, pair stability n/a, jda)
- [jda 15] Political speech does not have to be measured, proportional, tempered, or reasonable to be protected under article 19 of the Universal Declaration of Human Rights or article 10 of the European Convention on Human Rights and other human rights instruments.

### Cluster 22 (n=1, pair stability n/a, jda)
- [jda 2] All these features can be instrumentalized by different (and even antagonistic) political causes.

### Cluster 23 (n=1, pair stability n/a, jda)
- [jda 13] This includes its institutions and founding principles.

### Cluster 24 (n=1, pair stability n/a, jda)
- [jda 4] In many cases, identifying coded speech is a matter of context and judgement, taking account of these guidelines.

## Result 3: all-mpnet-base-v2|average|w0.1|list|k24

### Cluster 12 (n=21, pair stability 0.72, ihra+jda+nexus)
- [ihra para] Antisemitism is a certain perception of Jews, which may be expressed as hatred toward Jews.
- [ihra para] Rhetorical and physical manifestations of antisemitism are directed toward Jewish or non-Jewish individuals and/or their property, toward Jewish community institutions and religious facilities.
- [ihra para] Antisemitic acts are criminal when they are so defined by law (for example, denial of the Holocaust or distribution of antisemitic materials in some countries).
- [ihra para] Criminal acts are antisemitic when the targets of attacks, whether they are people or property – such as buildings, schools, places of worship and cemeteries – are selected because they are, or are perceived to be, Jewish or linked to Jews.
- [ihra para] Antisemitic discrimination is the denial to Jews of opportunities or services available to others and is illegal in many countries.
- [nexus para] Antisemitism consists of anti-Jewish beliefs, attitudes, actions or systemic conditions.
- [nexus 3] It is antisemitic to promote myths, stereotypes or attitudes about Zionism and/or Israel that derive from and/or reinforce antisemitic accusations and tropes.
- [nexus 4] It is antisemitic to use symbols and images that present all Jews as collectively guilty for the actions of the State of Israel.
- [nexus 5] It is antisemitic to attack and/or physically harm a Jew because of her/his relationship to Israel.
- [nexus 6] It is antisemitic to convey intense hostility toward Jews who are connected to Israel in a way that intentionally or irresponsibly (acting with disregard to potential violent consequences) provokes antisemitic violence.
- [nexus 7] It is antisemitic to treat Israel in a negative manner based on a claim that Jews alone should be denied the right to define themselves as a people and/or to exercise any form of self-determination.
- [nexus 8] It is antisemitic to advocate a political solution that denies Jews the right to define themselves as a people, thereby denying them — because they are Jews — the right to self-determination and/or to deny them the right to physical safety and full human, civil, and religious rights.
- [nexus 9] It is antisemitic to treat Israel differently solely because it is a Jewish state, using standards different than those applied to other countries.
- [nexus 1] As a general rule, criticism of Zionism and Israel, opposition to Israel’s policies, or nonviolent political action directed at the State of Israel and/or its policies should not, as such, be deemed antisemitic.
- [jda para] Antisemitism is discrimination, prejudice, hostility or violence against Jews as Jews (or Jewish institutions as Jewish).
- [jda 3] Antisemitism can be manifested in words, visual images, and deeds.
- [jda 3] Examples of antisemitic words include utterances that all Jews are wealthy, inherently stingy, or unpatriotic.
- [jda 3] Examples of antisemitic deeds are: assaulting someone because she or he is Jewish, attacking a synagogue, daubing swastikas on Jewish graves, or refusing to hire or promote people because they are Jewish.
- [jda 4] Antisemitism can be direct or indirect, explicit or coded.
- [jda 5] Denying or minimizing the Holocaust by claiming that the deliberate Nazi genocide of the Jews did not take place, or that there were no extermination camps or gas chambers, or that the number of victims was a fraction of the actual total, is antisemitic.
- [jda 6] Applying the symbols, images, and negative stereotypes of classical antisemitism (see guidelines 2 and 3) to the State of Israel.

### Cluster 8 (n=18, pair stability 0.84, ihra+jda+nexus)
- [ihra b1] Calling for, aiding, or justifying the killing or harming of Jews in the name of a radical ideology or an extremist view of religion.
- [ihra b2] Making mendacious, dehumanizing, demonizing, or stereotypical allegations about Jews as such or the power of Jews as collective — such as, especially but not exclusively, the myth about a world Jewish conspiracy or of Jews controlling the media, economy, government or other societal institutions.
- [ihra b3] Accusing Jews as a people of being responsible for real or imagined wrongdoing committed by a single Jewish person or group, or even for acts committed by non-Jews.
- [ihra b4] Denying the fact, scope, mechanisms (e.g. gas chambers) or intentionality of the genocide of the Jewish people at the hands of National Socialist Germany and its supporters and accomplices during World War II (the Holocaust).
- [ihra b5] Accusing the Jews as a people, or Israel as a state, of inventing or exaggerating the Holocaust.
- [ihra b6] Accusing Jewish citizens of being more loyal to Israel, or to the alleged priorities of Jews worldwide, than to the interests of their own nations.
- [ihra b7] Denying the Jewish people their right to self-determination, e.g., by claiming that the existence of a State of Israel is a racist endeavor.
- [ihra b9] Using the symbols and images associated with classic antisemitism (e.g., claims of Jews killing Jesus or blood libel) to characterize Israel or Israelis.
- [ihra b11] Holding Jews collectively responsible for actions of the state of Israel.
- [nexus para] It includes negative beliefs and feelings about Jews, hostile behavior directed against Jews (because they are Jews), and conditions that discriminate against Jews and significantly impede their ability to participate as equals in political, religious, cultural, economic, or social life.
- [nexus 3a] Characterizing Israel as being part of a sinister world conspiracy of Jewish control of the media, economy, government or other financial, cultural or societal institutions.
- [nexus 3b] Indiscriminately blaming suffering and injustices around the world on a hidden Jewish conspiracy or of being the maligning hand of Israel or Zionism.
- [nexus 3c] Holding individuals or institutions, because they are Jewish and a priori culpable of real or imagined wrongdoing committed by Israel.
- [nexus 3d] Considering Jews to be a priori incapable of setting aside their loyalty to the Jewish people and/or Israel.
- [nexus 3e] Denigrating or denying the Jewish identity of certain Jews because they are perceived as holding the “wrong” position (whether too critical or too favorable) on Israel.
- [jda 7] Holding Jews collectively responsible for Israel’s conduct or treating Jews, simply because they are Jewish, as agents of Israel.
- [jda 8] Requiring people, because they are Jewish, publicly to condemn Israel or Zionism (for example, at a political meeting).
- [jda 10] Denying the right of Jews in the State of Israel to exist and flourish, collectively and individually, as Jews, in accordance with the principle of equality.

### Cluster 11 (n=12, pair stability 0.87, ihra+jda+nexus)
- [ihra para] However, criticism of Israel similar to that leveled against any other country cannot be regarded as antisemitic.
- [nexus 2] Whether speech or conduct about Zionism and Israel is antisemitic should be based on the standards for speech or conduct that apply to antisemitic behavior in general.
- [nexus 3] Even contentious, strident, or harsh criticism of Israel for its policies and actions, including those that led to the creation of Israel, is not per se illegitimate or antisemitic.
- [nexus 4] Opposition to Zionism and/or Israel does not necessarily reflect specific anti-Jewish animus nor purposefully lead to antisemitic behaviors and conditions.
- [nexus 4] These motivations or attitudes toward Israel and/or Zionism do not necessarily constitute antisemitic behavior.
- [nexus 5] Paying disproportionate attention to Israel and treating Israel differently than other countries is not prima facie proof of antisemitism.
- [jda 1] What is true of racism in general is true of antisemitism in particular.
- [jda 13] It is not antisemitic to point out systematic racial discrimination.
- [jda 13] Thus, even if contentious, it is not antisemitic, in and of itself, to compare Israel with other historical cases, including settler-colonialism or apartheid.
- [jda 14] In the Israeli case they are not, in and of themselves, antisemitic.
- [jda 15] Criticism that some may see as excessive or contentious, or as reflecting a “double standard”, is not, in and of itself, antisemitic.
- [jda 15] In general, the line between antisemitic and non-antisemitic speech is different from the line between unreasonable and reasonable speech.

### Cluster 9 (n=8, pair stability 0.56, ihra+jda+nexus)
- [ihra para] Manifestations might include the targeting of the state of Israel, conceived as a Jewish collectivity.
- [ihra para] Antisemitism frequently charges Jews with conspiring to harm humanity, and it is often used to blame Jews for “why things go wrong.”
- [nexus para] As an embodiment of collective Jewish organization and action, Israel is a magnet for and a target of antisemitic behavior.
- [nexus para] Thus, it is important for Jews and their allies to understand what is and what is not antisemitic in relation to Israel.
- [jda 2] What is particular in classic antisemitism is the idea that Jews are linked to the forces of evil.
- [jda 2] This stands at the core of many anti-Jewish fantasies, such as the idea of a Jewish conspiracy in which “the Jews” possess hidden power that they use to promote their own collective agenda at the expense of other people.
- [jda 2] This linkage between Jews and evil continues in the present: in the fantasy that “the Jews” control governments with a “hidden hand”, that they own the banks, control the media, act as “a state within a state”, and are responsible for spreading disease (such as Covid-19).
- [jda 4] Similarly, portraying Israel as the ultimate evil or grossly exaggerating its actual influence can be a coded way of racializing and stigmatizing Jews.

### Cluster 10 (n=3, pair stability 0.45, nexus)
- [nexus 1] All claims of antisemitism made by Jews, like all claims of discrimination and oppression in general, should be given serious attention.
- [nexus 2] Using accusations of antisemitism as a tool to suppress criticism of Israel is dangerous on many levels.
- [nexus 2] It distracts attention from bona fide antisemitism, infringes on the principle of freedom of expression, and militates against constructive dialogue and debate among people with differing opinions.

### Cluster 14 (n=2, pair stability 0.06, ihra+jda)
- [ihra b10] Drawing comparisons of contemporary Israeli policy to that of the Nazis.
- [jda 13] Evidence-based criticism of Israel as a state.

### Cluster 15 (n=2, pair stability 1.00, jda)
- [jda 11] Supporting the Palestinian demand for justice and the full grant of their political, national, civil, and human rights, as encapsulated in international law.
- [jda 12] Criticizing or opposing Zionism as a form of nationalism, or arguing for a variety of constitutional arrangements for Jews and Palestinians in the area between the Jordan River and the Mediterranean.

### Cluster 1 (n=1, pair stability n/a, nexus)
- [nexus 5] (There are numerous reasons for devoting special attention to Israel and treating Israel differently, e.g., some people care about Israel more; others may pay more attention because Israel has a special relationship with the United States and receives $4 billion in American aid).

### Cluster 2 (n=1, pair stability n/a, jda)
- [jda 9] Assuming that non-Israeli Jews, simply because they are Jews, are necessarily more loyal to Israel than to their own countries.

### Cluster 3 (n=1, pair stability n/a, nexus)
- [nexus 4] For example, someone might oppose the principle of nationalism or ethnonationalist ideology.

### Cluster 4 (n=1, pair stability n/a, jda)
- [jda 1] It is racist to essentialize (treat a character trait as inherent) or to make sweeping negative generalizations about a given population.

### Cluster 5 (n=1, pair stability n/a, ihra)
- [ihra para] It is expressed in speech, writing, visual forms and action, and employs sinister stereotypes and negative character traits.

### Cluster 6 (n=1, pair stability n/a, jda)
- [jda 3] In antisemitic caricatures, Jews are often depicted as grotesque, with big noses and associated with wealth.

### Cluster 7 (n=1, pair stability n/a, jda)
- [jda 4] For example, “the Rothschilds control the world” is a coded statement about the alleged power of “the Jews” over banks and international finance.

### Cluster 13 (n=1, pair stability n/a, jda)
- [jda 12] It is not antisemitic to support arrangements that accord full equality to all inhabitants “between the river and the sea”, whether in two states, a binational state, unitary democratic state, federal state, or in whatever form.

### Cluster 16 (n=1, pair stability n/a, jda)
- [jda 13] It also includes its policies and practices, domestic and abroad, such as the conduct of Israel in the West Bank and Gaza, the role Israel plays in the region, or any other way in which, as a state, it influences events in the world.

### Cluster 17 (n=1, pair stability n/a, nexus)
- [nexus 4] Similarly, someone’s personal or national experience may have been adversely affected by the creation of the State of Israel.

### Cluster 18 (n=1, pair stability n/a, jda)
- [jda 13] In general, the same norms of debate that apply to other states and to other conflicts over national self-determination apply in the case of Israel and Palestine.

### Cluster 19 (n=1, pair stability n/a, ihra)
- [ihra b8] Applying double standards by requiring of it a behavior not expected or demanded of any other democratic nation.

### Cluster 20 (n=1, pair stability n/a, jda)
- [jda 14] Boycott, divestment, and sanctions are commonplace, non-violent forms of political protest against states.

### Cluster 21 (n=1, pair stability n/a, jda)
- [jda 15] Political speech does not have to be measured, proportional, tempered, or reasonable to be protected under article 19 of the Universal Declaration of Human Rights or article 10 of the European Convention on Human Rights and other human rights instruments.

### Cluster 22 (n=1, pair stability n/a, jda)
- [jda 2] All these features can be instrumentalized by different (and even antagonistic) political causes.

### Cluster 23 (n=1, pair stability n/a, jda)
- [jda 13] This includes its institutions and founding principles.

### Cluster 24 (n=1, pair stability n/a, jda)
- [jda 4] In many cases, identifying coded speech is a matter of context and judgement, taking account of these guidelines.