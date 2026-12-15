import json,random, pathlib, fractions
from collections import Counter
R=random.Random(2027); L=[]; Q=[]
def lesson(id,subject,title,body,example,recall):
 L.append(dict(id=id,subject=subject,title=title,body=body,example=example,recall=recall))
def q(t,p,a,wrong,e,d='Core'):
 opts=[str(a)]+[str(x) for x in wrong]; assert len(set(opts))==4,(p,opts)
 R.shuffle(opts); Q.append(dict(id=f'q{len(Q)+1}',topic=t,prompt=p,options=opts,answer=opts.index(str(a)),explanation=e,difficulty=d))
def rows(t,s):
 for line in s.strip().splitlines():
  p,a,b,c,d,e=line.split('|');q(t,p,a,[b,c,d],e)
lesson('vocab','Verbal','Word meaning & context clues','A synonym has a similar meaning; an antonym has an opposite meaning. Context clues may be definitions, examples, contrasts (although, unlike), or consequences. Infer the meaning that fits the sentence, not merely a familiar word. Check part of speech and tone.','“The clerk was meticulous, checking every entry twice.” Meticulous means very careful, not slow or careless.','What clue signals a contrast? Words such as however, unlike, although.')
lesson('completion','Verbal','Sentence completion','Read the entire sentence before examining choices. Identify the missing part of speech and the logical connection: because = reason; therefore = result; although = contrast; moreover = addition. With paired connectors, use both correctly.','Although the task was difficult, she completed it. The second clause contrasts with the first.','Which connector introduces a consequence? Therefore.')
lesson('grammar','Verbal','Grammar & error recognition','Find the actual subject, not the nearest noun. A singular subject takes a singular present-tense verb. Each/every normally takes singular agreement. Use consistent tense; pronouns must have clear antecedents. Use fewer for countable nouns, less for mass nouns; between for distinct items and among for groups. Check parallel structure: use matching grammatical forms.','The list of applicants IS on the desk. The subject is list, not applicants.','Which is correct: Each of the files is/are ready? Is.')
lesson('structure','Verbal','Sentence structure','An independent clause expresses a complete thought. A dependent clause needs a main clause. Avoid fragments and comma splices; join independent clauses with a period, semicolon, or comma plus coordinating conjunction. Place modifiers next to what they describe.','Wrong: Having finished the report, the computer was shut down. Correct: Having finished the report, Ana shut down the computer.','How can two independent clauses be joined? Semicolon or comma plus coordinating conjunction.')
lesson('paragraph','Verbal','Paragraph organization','Find the opening sentence introducing the topic. Follow referents (this, these, he), chronological signals, cause and effect, and transition words. General ideas usually precede examples. The conclusion summarizes or recommends an action.','1. The office launched an online system. 2. Applicants used it to submit forms. 3. As a result, queues shortened. This order introduces the system before explaining its effects.','Why should a sentence using “this policy” rarely open a paragraph? It usually refers to an earlier idea.')
lesson('reading','Verbal','Reading comprehension','Separate main idea from details. For inference, choose what follows from the passage, not outside knowledge. Identify author purpose, tone, and evidence. Be skeptical of extreme choices (always, never) unless the passage supports them.','If a passage says a pilot reduced queues in two offices, do not conclude it will reduce queues everywhere. The result is limited to the pilot.','What is the difference between stated detail and inference? A detail is explicit; an inference is supported but unstated.')
lesson('filipino','Verbal','Filipino: gamit, talasalitaan at pagbasa','Ang ng ay karaniwang ginagamit sa layon o pagmamay-ari (bumili ng pagkain); ang nang ay ginagamit sa paraan, oras o pag-uulit (tumakbo nang mabilis; nang dumating siya). Karaniwang rin/raw pagkatapos ng patinig o w/y, din/daw pagkatapos ng ibang katinig. Ang pang-ugnay ay nagdurugtong ng kaisipan. Hanapin ang pangunahing diwa at pahiwatig ng teksto.','Sumagot siya nang maayos. Bumili siya ng papel. “Maayos” ang paraan ng pagsagot; “papel” ang layon.','Alin ang tama: naglakad ng/nang mabilis? Nang mabilis.')
lesson('operations','Numerical','Arithmetic & order of operations','Group parentheses first, then exponents, multiplication/division left to right, addition/subtraction left to right. Negative × negative is positive. Divisibility: 2 even, 3 digit sum divisible by 3, 5 ends in 0 or 5, 9 digit sum divisible by 9. Use estimation to reject impossible answers.','18 − 6 ÷ 3 × 2 = 18 − 2 × 2 = 14.','What is 24 ÷ 6 × 2? 8, not 2.')
lesson('fractions','Numerical','Fractions & decimals','Simplify by dividing numerator and denominator by their GCF. Add/subtract using a common denominator. Multiply straight across. Divide by multiplying by the reciprocal. Convert fractions to decimals by division; align decimal places for addition.','3/4 + 2/3 = 9/12 + 8/12 = 17/12 = 1 5/12.','What is 3/5 ÷ 2/7? 21/10.')
lesson('percent','Numerical','Percentages, discounts & profit','Percent means per hundred. Part = rate × base. Rate = part/base. Percent change = (new − old)/old × 100%. Discounted price = original × (1 − rate). Profit = selling price − cost; markup uses cost as base. Successive percentage changes multiply factors rather than adding rates.','A ₱800 item discounted 15% costs ₱680. A later 10% increase gives ₱748, not ₱760.','What is 35% of 180? 63 (30% + 5%).')
lesson('ratio','Numerical','Ratio, proportion & averages','A ratio compares quantities in the same units. To share a total in ratio a:b, divide by a+b and multiply each share. Direct proportions have constant quotient; inverse proportions have constant product. Mean = sum/count; weighted mean = total weighted values/total weight.','Divide ₱600 in ratio 2:3: one part is ₱120; shares are ₱240 and ₱360.','Mean of 12, 18, 24? 18.')
lesson('sequence','Numerical','Number sequences','Test constant differences, constant ratios, second differences, alternating rules, and interleaved subsequences. Arithmetic sequence nth term = a+(n−1)d. Geometric nth term = ar^(n−1). A short list can have several patterns; choose the simplest consistent with options.','2, 5, 10, 17, 26: differences 3,5,7,9; next difference 11; next term 37.','Next term 3, 9, 27, 81? 243.')
lesson('algebra','Numerical','Algebra & age problems','Define the unknown. Translate words into an equation. Perform the same operation on both sides. For ages, express every age at the same time; age differences stay constant. Check the solution in the original statement.','Ana is twice Ben’s age; their ages total 36. Let Ben=x, Ana=2x. 3x=36, so Ben=12.','Solve 3x+7=28. x=7.')
lesson('rates','Numerical','Work, travel & unit rates','Distance = speed × time. Convert minutes to hours when speed is km/h. Work rates add when workers cooperate: 1/a + 1/b jobs per hour. Combined time is reciprocal of the sum. Average speed = total distance/total time, not necessarily the average of speeds.','A job takes A 6 hours and B 3 hours. Together: 1/6+1/3=1/2 job/hour, so 2 hours.','At 60 km/h for 90 minutes, distance? 90 km.')
lesson('money','Numerical','Interest, mixtures & practical problems','Simple interest I=Prt, where r is decimal annual rate and t years; amount=P+I. For mixtures, conserve the amount of the ingredient: c₁v₁+c₂v₂=c₃(v₁+v₂). Label units, identify what is asked and check reasonableness.','₱5,000 at 4% simple annual interest for 2 years earns ₱400.','Mix 2 L of 10% with 2 L of 30%. Concentration? 20%.')
lesson('analogy','Analytical','Word analogies','State the relationship between the first pair precisely: tool/use, part/whole, worker/workplace, cause/effect, degree, synonym or antonym. Preserve direction and grammatical category.','Thermometer : temperature :: scale : weight. Each instrument measures the second item.','Seed : plant :: egg : ? A young animal (development relationship).')
lesson('logic','Analytical','Symbolic logic & syllogisms','If P then Q is false only when P is true and Q false. Its contrapositive “if not Q then not P” is equivalent. The converse and inverse are not guaranteed. All A are B does not mean all B are A or that A exists. Some means at least one. No A are B means sets do not overlap.','All auditors are employees. No employees are robots. Therefore no auditors are robots.','If approved, then signed. Not signed. What follows? Not approved.')
lesson('patterns','Analytical','Abstract patterns & arrangements','Track one feature at a time: rotation, number, fill, position, alternating symbols. For ordering, translate constraints into inequalities or a diagram; test options against every rule. For letter patterns, use A=1 through Z=26.','A, C, F, J, O: steps +2,+3,+4,+5; next +6 gives U.','What follows ▲ ● ▲ ● ▲? ●.')
lesson('inference','Analytical','Assumptions & conclusions','An assumption is an unstated premise needed by the reasoning. Negate a proposed necessary assumption: if the argument collapses, it is likely required. A conclusion follows from evidence, not merely what is plausible. Correlation alone does not establish causation.','“Extend office hours to reduce queues” assumes at least some clients can use the extra hours. It does not assume everyone will do so.','Does an observed correlation prove cause? No.')
lesson('data','Analytical','Data interpretation','Read title, units, labels and time period before calculating. Compare absolute difference versus relative percentage change. Share = category/total. Check whether averages are weighted. Do not infer causation from a chart.','Applications rose from 80 to 100: +20 applications, or +25% relative to 80.','If 45 of 150 applicants pass, what percentage? 30%.')
lesson('constitution','General','1987 Constitution: government & rights','Article II sets state principles; Article III protects rights including due process, equal protection, speech and religion, and safeguards against unreasonable searches. Article IV concerns citizenship; V suffrage; VI Congress (Senate and House); VII executive; VIII judiciary; IX constitutional commissions (CSC, COMELEC, COA); X local government; XI accountability. Congress makes laws, President executes laws, courts interpret and resolve legal disputes. The Senate has 24 senators; President has a six-year term without reelection. The Supreme Court consists of the Chief Justice and 14 Associate Justices. Public office is a public trust.','A public employee denied a lawful opportunity to respond to allegations may raise due-process concerns. Specific procedures depend on applicable law.','Which three constitutional commissions are listed in Article IX? CSC, COMELEC and COA.')
lesson('ethics','General','RA 6713: public service ethics','Section 4 sets eight norms: public interest, professionalism, justness and sincerity, political neutrality, responsiveness to the public, nationalism and patriotism, commitment to democracy, simple living. Section 5 requires responses to public communications within 15 working days, annual performance reports within 45 working days after year-end, prompt processing, immediate attention to personal transactions, and public accessibility of documents subject to law. Section 7 restricts financial interests, conflicting outside employment, misuse of confidential information, and solicitation or acceptance of gifts connected with official duties, subject to statutory exceptions. Section 8 generally requires SALN filing within 30 days of assumption, by April 30 annually, and within 30 days after separation, with statutory exceptions. Section 9 addresses conflicts and divestment.','A licensing officer must not solicit a gift from an applicant in exchange for faster processing. The public interest takes priority.','What is the Section 5 period for responding to public letters? 15 working days.')
lesson('rights','General','Peace & human rights','Human rights arise from human dignity and apply without discrimination. Civil and political rights include expression, equality and fair process; economic, social and cultural rights include education, health and work. Rights may be subject to lawful limitations in appropriate circumstances. Peace includes nonviolent conflict resolution, dialogue, justice and addressing structural causes of conflict. The Philippine Commission on Human Rights is established under Article XIII; it investigates human rights violations involving civil and political rights.','Mediation uses a neutral facilitator to help parties reach an agreement rather than imposing a decision.','What principle means rights apply to everyone? Universality.')
lesson('environment','General','Environment management & protection','Prioritize prevention, reduction, reuse, recycling, and appropriate disposal. RA 9003 concerns ecological solid waste management; RA 8749 concerns air quality; RA 9275 concerns water quality; RA 7586 as amended by RA 11038 concerns protected areas; RA 9729 concerns climate change policy. Mitigation reduces emissions or increases sinks; adaptation reduces vulnerability to impacts. Biodiversity protects ecosystem resilience. The Constitution recognizes the right to a balanced and healthful ecology (Article II, Section 16).','Separating recyclables and composting food scraps reduces residual waste. Flood-resilient drainage is adaptation; cleaner power is mitigation.','Which law concerns ecological solid waste management? RA 9003.')
rows('vocab','''Choose the closest meaning of concise.|Brief and clear|Uncertain|Angry|Decorative|Concise expresses ideas in few words.
A resilient worker is able to ____ after a setback.|Recover|Conceal|Complain|Withdraw|Resilience means recovering after difficulty.
Choose the opposite of scarce.|Abundant|Rare|Limited|Costly|Abundant means plentiful.
The committee deferred the decision until Friday. Deferred means:|Postponed|Approved|Rejected|Announced|The time clue until Friday implies postponement.
An impartial judge is:|Unbiased|Inexperienced|Indecisive|Indifferent|Impartial means fair and not favoring either side.
The instructions were ambiguous. This means they were:|Open to multiple interpretations|Very detailed|Legally binding|Easy to follow|Ambiguity permits more than one interpretation.
Choose the synonym of diligent.|Hardworking|Careless|Hesitant|Proud|Diligence is sustained careful effort.
Choose the antonym of obsolete.|Current|Ancient|Outdated|Unused|Obsolete means no longer current.
The evidence corroborated the statement.|Confirmed|Contradicted|Concealed|Invented|To corroborate is to support with evidence.
A prudent decision is:|Careful and sensible|Hasty|Unlawful|Extravagant|Prudence is sound judgment and caution.
The clerk rectified the error.|Corrected|Repeated|Ignored|Published|Rectify means correct.
The mayor's remarks were candid.|Frank|Secretive|Vague|Hostile|Candid means open and honest.
A feasible proposal is:|Practicable|Impossible|Expensive|Unpopular|Feasible means capable of being done.
Choose the opposite of explicit.|Implicit|Obvious|Direct|Precise|Explicit is stated directly; implicit is suggested.
The supplies were depleted.|Used up|Expanded|Discovered|Counted|Deplete means reduce or exhaust.
A benevolent person is:|Kind|Cruel|Wealthy|Timid|Benevolence is goodwill.
The manager scrutinized the report.|Examined closely|Discarded|Summarized|Signed blindly|Scrutinize means inspect carefully.
An arbitrary rule is based on:|Personal whim rather than reason|Strong evidence|A fixed formula|Public consensus|Arbitrary decisions lack a consistent reason.
The officer was reluctant to sign.|Unwilling|Eager|Unable|Required|Reluctant means hesitant or unwilling.
The process is cumbersome.|Awkward and difficult|Rapid|Transparent|Automatic|Cumbersome describes something unwieldy.''')
rows('completion','''The road was flooded; ____, the office closed early.|therefore|however|although|unless|The closure is a consequence.
____ the report was long, it was easy to understand.|Although|Because of|Despite of|Therefore|Although introduces a contrast between length and clarity.
She brought an umbrella ____ rain was forecast.|because|unless|although|whereas|Because introduces the reason.
The form must be complete; ____, it will be returned.|otherwise|similarly|moreover|indeed|Otherwise introduces the consequence if the condition fails.
Neither the officer ____ the clerk was absent.|nor|or|and|but|Neither pairs with nor.
The system is not only efficient ____ also reliable.|but|and|or|so|The correlative construction is not only ... but also.
The meeting was postponed ____ the power outage.|because of|although|unless|because|Because of takes a noun phrase.
Submit the form ____ you leave.|before|despite|due to|instead|Before introduces a time clause.
The first plan was costly; ____, the second was affordable.|in contrast|therefore|for example|likewise|The second idea contrasts with the first.
You may enter ____ you present valid identification.|provided that|in spite of|as a result|whereas|Provided that expresses a condition.''')
rows('grammar','''Choose the correct sentence.|Each of the applicants has a receipt.|Each of the applicants have a receipt.|Each of the applicants having a receipt.|Each of the applicants were a receipt.|Each takes singular agreement.
The documents on the table ____ confidential.|are|is|was|has|Documents is plural.
Choose the correct sentence.|She has worked here since 2020.|She works here since 2020.|She have worked here since 2020.|She worked here since 2020 and still does now every day since.|Present perfect suits continuing action with since.
There are ____ errors in the revised report.|fewer|less|much|little|Errors are countable.
Choose the parallel list.|Reading, writing, and speaking|Reading, to write, and speaking|To read, writing, and spoken|Read, writing, and to speak|Parallel forms are all gerunds.
Neither the manager nor the employees ____ available.|are|is|was|has|Agreement with the nearer plural subject in this construction.
The equipment ____ delivered yesterday.|was|were|are|have|Equipment is a singular mass noun.
Choose the correct possessive for uniforms belonging to multiple employees.|The employees' uniforms were issued.|The employees uniforms were issued.|The employees's uniforms were issued.|The employees uniforms' were issued.|Plural employees ends in s; add apostrophe.
Choose the correct sentence.|The information is accurate.|The informations are accurate.|The information are accurate.|The informations is accurate.|Information is generally uncountable.
Identify the incorrect word: The list of requirements are posted.|are|list|requirements|posted|The singular subject list requires is.
Identify the incorrect word: She completed the task quick.|quick|She|completed|task|The verb needs the adverb quickly.
The supervisor and the clerk ____ the files every morning.|check|checks|checking|has checked|Two distinct subjects joined by and take plural agreement.
Choose the correct sentence.|If I were you, I would review daily.|If I was you, I will reviewed daily.|If I am you, I would reviewed daily.|If I be you, I will reviewing daily.|Hypothetical condition uses were and would + base verb.
The office received ____ than ten complaints.|fewer|less|least|fewest|Fewer modifies a countable plural noun.
Choose the correct sentence.|Its cover is torn.|It's cover is torn.|Its' cover is torn.|It cover is torn.|Its is possessive; it's is it is.
The employees ____ their reports before the meeting started.|had submitted|has submitted|submit|have submitting|Past perfect marks an earlier past action.''')
rows('structure','''Which is a complete sentence?|The committee approved the proposal.|Because the committee approved the proposal.|After the committee meeting.|While the clerk was waiting.|Only the first has an independent clause.
Correct the comma splice: The office opened, clients entered.|The office opened, and clients entered.|The office opened clients entered.|The office opened, clients entering.|The office opened, and entering clients.|Use comma plus coordinating conjunction.
Choose the sentence with a clear modifier.|Walking to work, Ana saw a dog.|Walking to work, a dog was seen by Ana.|Walking to work, the rain began.|Walking to work, the building appeared.|Ana is the person walking.
Which is correctly punctuated?|The files are ready; the clerk will deliver them.|The files are ready, the clerk will deliver them.|The files are ready the clerk will deliver them.|The files are ready; because the clerk will deliver them.|A semicolon joins independent clauses.
Choose the clearest sentence.|The clerk gave the applicant a receipt.|A receipt by clerk applicant given.|The applicant a receipt the clerk gave it.|Given the clerk a receipt by the applicant was.|Subject–verb–object gives a complete clear statement.
Which is a sentence fragment?|Because the printer was broken.|The printer was broken.|The printer was broken, so we waited.|We waited because the printer was broken.|A because-clause needs a main clause.''')
rows('paragraph','''Arrange: A. Finally, she submitted the form. B. First, she downloaded it. C. Next, she filled it out.|B-C-A|A-B-C|C-A-B|B-A-C|Chronological markers give the order.
Arrange: A. This reduced waiting time. B. The office introduced appointments. C. Clients arrived at scheduled times.|B-C-A|A-B-C|C-A-B|B-A-C|Introduce the policy, describe its operation, then result.
Arrange: A. For example, paper can be recycled. B. Waste reduction protects resources. C. Thus, everyone can help conserve materials.|B-A-C|C-A-B|A-C-B|A-B-C|General claim, example, conclusion.
Arrange: A. She reported the error. B. The records were corrected. C. Ana discovered a duplicate entry.|C-A-B|A-B-C|B-C-A|C-B-A|Discovery precedes report and correction.
Which is the best opening sentence for a paragraph about efficient offices?|Efficient offices use several strategies to serve clients.|For this reason, they shortened the form.|It also saves time.|These results were impressive.|The opening introduces the topic without unexplained references.
Arrange: A. As a result, the seedlings grew. B. They watered them daily. C. Volunteers planted seedlings.|C-B-A|B-A-C|A-C-B|C-A-B|Plant, maintain, then observe result.''')
rows('reading','''A pilot program cut average waiting time from 40 to 25 minutes in two offices. What is directly supported?|Waiting time fell in the pilot offices.|Every office will improve.|The program has no costs.|All clients were satisfied.|Only the measured pilot result is stated.
The town added bike lanes to improve road safety. Officials will measure accidents next year. What is not yet established?|Whether accidents decreased|The town added bike lanes|The intended goal|The planned measurement|The passage states the goal, not the outcome.
A library extended its hours after a survey showed many workers could visit only after 5 p.m. Main idea?|The library adjusted hours to meet user needs.|The survey was about book prices.|Workers dislike reading.|All libraries close at 5 p.m.|The change responds to users' schedule.
“While online forms can save time, some residents need assistance.” What is the tone?|Balanced|Furious|Mocking|Triumphant|The author acknowledges both benefit and limitation.
The office received 100 forms, but only complete forms were processed. Can we infer all 100 were processed?|No, completeness is unknown.|Yes, all were complete.|Yes, all were processed automatically.|No forms were processed.|The number of complete forms is unstated.
A memo instructs staff to turn off unused lights and report water leaks. Its primary purpose is to:|Encourage resource conservation|Announce layoffs|Describe a fire drill|Advertise appliances|Both actions conserve resources.''')
rows('filipino','''Piliin ang wasto: Kumain siya ____ tahimik.|nang|ng|na|ni|Nang ang pananda ng paraan.
Piliin ang wasto: Bumili siya ____ gulay.|ng|nang|na|ni|Ng ang pananda ng layon.
Piliin ang katumbas ng also: Ako ____ ay sasama.|rin|din|daw|raw|Rin ang karaniwang kasunod ng patinig.
Piliin ang kasingkahulugan ng masigasig.|Masipag|Tamad|Mahina|Mabagal|Ang masigasig ay pursigido at masipag.
Ano ang kasalungat ng matipid?|Magastos|Masinop|Maingat|Masipag|Magastos ang kabaligtaran ng matipid.
“Bagaman umuulan, nagpatuloy ang pulong.” Ano ang ugnayan?|Pagsalungat|Sanhi lamang|Pagkakasunod|Paghahambing ng bilang|Bagaman ay nagpapakita ng pagsalungat.
Piliin ang wasto: ____ dumating siya, nagsimula ang pulong.|Nang|Ng|Ni|Kay|Nang ang ginagamit sa sugnay na nagsasaad ng oras.
Ano ang kahulugan ng salitang payak?|Simple|Magulo|Mahal|Matayog|Payak ay simple o hindi masalimuot.
Piliin ang wasto: Nagbasa siya ____ nagbasa.|nang|ng|ni|kay|Nang ang ginagamit sa pag-uulit ng pandiwa.
“Maraming puno ang itinanim upang mabawasan ang init.” Ano ang layunin?|Mabawasan ang init|Dagdagan ang trapiko|Putulin ang puno|Palakihin ang gastos|Ang upang ay nagpapahayag ng layunin.
Alin ang kasalungat ng lantad?|Lihim|Hayag|Bukas|Malinaw|Ang lihim ay hindi lantad.
Piliin ang wasto: Siya ay mabilis ____ maglakad.|na|ng|nang|ni|Mabilis na maglakad: pang-angkop na.''')
rows('analogy','''Thermometer : temperature :: ruler : ?|Length|Weight|Time|Speed|Instrument measures quantity.
Bird : nest :: bee : ?|Hive|Wing|Honey|Flower|Animal to dwelling.
Chapter : book :: stanza : ?|Poem|Letter|Sentence|Dictionary|Part to whole.
Author : novel :: composer : ?|Symphony|Paintbrush|Building|Court|Creator to work.
Cold : hot :: scarce : ?|Abundant|Rare|Small|Expensive|Opposite relationship.
Knife : cut :: pen : ?|Write|Erase|Fold|Measure|Tool to function.
Pediatrician : children :: veterinarian : ?|Animals|Plants|Machines|Buildings|Professional to patients.
Seed : plant :: caterpillar : ?|Butterfly|Leaf|Nest|Soil|Developmental stage to later form.
Minute : hour :: centimeter : ?|Meter|Kilogram|Liter|Second|Smaller unit to larger unit of same dimension.
Court : judge :: classroom : ?|Teacher|Doctor|Pilot|Farmer|Workplace to professional.''')
rows('logic','''All nurses are trained. All trained people passed orientation. What follows?|All nurses passed orientation.|All trained people are nurses.|All people who passed are nurses.|No nurses passed.|Transitive inclusion.
If the file is approved, it is signed. It is not signed. What follows?|It is not approved.|It is approved.|It is signed.|No conclusion about approval is possible.|Contrapositive.
If it rains, the ground is wet. The ground is wet. What follows?|Rain is possible but not certain.|It definitely rained.|It definitely did not rain.|The ground is dry.|Affirming the consequent is invalid.
No A are B. Some C are A. What follows?|Some C are not B.|All C are B.|No C exist.|All A are C.|The C that are A cannot be B.
All A are B. What must follow?|No A is outside B.|All B are A.|Some A exist.|No B exists.|Universal inclusion does not establish existence or converse.
If P is true and Q is false, P AND Q is:|False|True|Unknown|Both true and false|AND requires both to be true.
If P is false and Q is true, P OR Q (inclusive) is:|True|False|Unknown|Both false and true|Inclusive OR requires at least one true operand.
If P implies Q, which statement is equivalent?|Not Q implies not P|Q implies P|Not P implies not Q|P implies not Q|The contrapositive is equivalent.''')
rows('inference','''The office adds an online queue to reduce physical waiting. Which assumption is necessary for the plan to work?|Some clients can use the online queue.|Every client owns two phones.|All staff prefer technology.|The office has no windows.|At least some clients must be able to use the system.
A survey of 20 clients found 15 satisfied. Which conclusion is justified?|75% of surveyed clients were satisfied.|75% of all residents are satisfied.|All future clients will be satisfied.|The office has no problems.|The result applies directly to the sample.
An agency proposes training to reduce errors. Which assumption supports the proposal?|Training can address at least some causes of errors.|All errors are intentional.|Training has no costs.|Every worker will resign.|Training must plausibly address relevant causes.
Sales rose after an advertisement. What can be concluded?|Sales rose after the advertisement.|The advertisement definitely caused the rise.|No other factor affected sales.|Sales will rise forever.|Timing alone does not prove cause.
A city plans to improve lighting to make walking safer. Which assumption matters?|Poor lighting contributes to at least some walking hazards.|All residents walk at night.|Lighting eliminates all crime.|Every street is already bright.|The intervention needs to address a relevant hazard.
All submitted applications were counted; 12 lacked signatures. What follows?|At least 12 submitted applications were incomplete in that respect.|Only 12 applications were submitted.|All applications were signed.|No applications were counted.|The evidence establishes the missing signatures, not total applications.''')
rows('constitution','''Which article contains the Bill of Rights?|Article III|Article I|Article VI|Article XI|Article III sets out the Bill of Rights.
Which branch enacts statutes?|Legislative|Executive|Judicial|Military|Congress exercises legislative power under Article VI.
Which branch generally executes laws?|Executive|Legislative|Judicial|Constitutional commissions collectively|Executive power is vested in the President under Article VII.
Which body has judicial power?|Supreme Court and lower courts established by law|Senate alone|Cabinet alone|Civil Service Commission alone|Article VIII vests judicial power in the courts.
How many senators are provided in the Constitution?|24|12|30|36|Article VI Section 2 provides 24 senators.
What is the President's regular term?|6 years|3 years|4 years|8 years|Article VII Section 4 provides six years.
Which commission audits government accounts?|COA|COMELEC|CSC|CHR|Article IX-D concerns the Commission on Audit.
Which constitutional commission administers elections?|COMELEC|COA|CSC|CHED|Article IX-C concerns elections.
Which commission is the central personnel agency of government?|CSC|COA|COMELEC|DOJ|Article IX-B Section 3 identifies the central personnel agency.
Public office is a public _____.|trust|privilege for life|business|inheritance|Article XI Section 1 states this principle.
What principle protects persons from arbitrary deprivation of life, liberty or property?|Due process|Tax exemption|Executive privilege|Diplomatic immunity|Article III Section 1 protects due process.
What right is protected by Article III Section 4?|Freedom of speech and expression|Automatic promotion|Free travel abroad in every situation|Unlimited private property|Section 4 protects speech, expression, press, assembly and petition.
Who presides over the Senate?|Senate President|Chief Justice|Vice President|Speaker of the House|Article VI Section 16 provides for election of Senate President.
Which chamber has exclusive power to initiate impeachment cases?|House of Representatives|Senate|Supreme Court|Cabinet|Article XI Section 3 assigns initiation to the House.
Which body has sole power to try and decide impeachment cases?|Senate|House of Representatives|CSC|COA|Article XI Section 3 assigns trial and decision to the Senate.
What is the minimum voting age under Article V, subject to other qualifications?|18|16|21|25|Article V Section 1 provides age 18.
What article addresses citizenship?|Article IV|Article II|Article VII|Article IX|Article IV is Citizenship.
What article addresses local government?|Article X|Article V|Article III|Article XIV|Article X is Local Government.
Which right is protected by Article III Section 2?|Security against unreasonable searches and seizures|Unrestricted access to every private record|Automatic acquittal|Unlimited government employment|Section 2 protects against unreasonable searches and seizures.
How many Associate Justices sit on the Supreme Court under the Constitution?|14|12|15|24|Article VIII Section 4 provides one Chief Justice and 14 Associate Justices.''')
rows('ethics','''Which law establishes a code of conduct for public officials and employees?|RA 6713|RA 9003|RA 8749|RA 9275|RA 6713 is the public ethics law.
What should take priority over personal interest?|Public interest|Family business|Political party advantage|Personal convenience|Section 4(a) requires commitment to public interest.
A clerk serves clients regardless of political affiliation. Which norm?|Political neutrality|Simple living|Nationalism|Personal loyalty|Section 4(d) requires service without unfair political discrimination.
An officer performs duties competently and carefully. Which norm?|Professionalism|Partisanship|Extravagance|Nepotism|Section 4(b) emphasizes competence and dedication.
What norm discourages extravagant displays of wealth?|Simple living|Political neutrality|Responsiveness|Nationalism|Section 4(h) encourages modest living appropriate to position and income.
Under Section 5, public communications must generally receive a response within how many working days?|15|5|30|45|Section 5(a) provides 15 working days.
The annual performance report is due within how many working days after year-end under Section 5(b)?|45|15|30|60|Section 5(b) specifies 45 working days.
What is the regular annual SALN deadline stated in Section 8?|April 30|January 1|June 30|December 31|Section 8 states on or before April 30 every year thereafter.
SALN stands for:|Statement of Assets, Liabilities and Net Worth|Statement of Annual Leave and National Work|System of Accounts and Local Notices|Summary of Administrative Legal Notes|This is the statutory disclosure document.
A licensing officer asks an applicant for cash to expedite a permit. This is:|Prohibited solicitation related to official duties|A normal fee without documentation|Required professionalism|An example of simple living|Section 7(d) prohibits solicitation or acceptance in connection with official duties subject to statutory terms.
An employee uses confidential official information to benefit a private business. This is:|Prohibited misuse of information|Always permissible after hours|A required disclosure|Political neutrality|Section 7(c) restricts misuse of confidential information.
An official holds a financial interest in a transaction requiring their own office's approval. What does Section 7(a) say?|It is prohibited.|It is mandatory.|It is always allowed if small.|It is allowed if informal.|The law prohibits direct or indirect financial/material interests in such transactions.
Under Section 5(c), official papers should as far as practicable contain no more than how many signatories?|3|1|5|10|The section specifies not more than three as far as practicable.
The usual SALN filing period upon assumption of office is:|Within 30 days|Within 15 days|Within 90 days|Within one year|Section 8 provides 30 days, subject to statutory exceptions.
Which action demonstrates responsiveness to the public?|Explaining requirements clearly|Ignoring inquiries|Creating unnecessary procedures|Favoring friends|Section 4(e) calls for prompt and adequate service.
What norm involves loyalty to the Republic and Filipino people?|Nationalism and patriotism|Simple living|Political neutrality|Private loyalty|Section 4(f) identifies this norm.''')
rows('rights','''Human rights apply to everyone. What principle is this?|Universality|Exclusivity|Partisanship|Seniority|Rights are grounded in human dignity.
Which is a civil and political right?|Freedom of expression|Guaranteed wealth|Automatic government employment|Unlimited profit|Expression is a civil and political right.
Which is an economic, social and cultural right?|Right to education|Right to impersonate officials|Right to evade taxes|Right to discriminate|Education is a recognized social right.
Which approach uses a neutral facilitator to help parties reach agreement?|Mediation|Retaliation|Coercion|Discrimination|Mediation facilitates voluntary resolution.
Which institution investigates civil and political human rights violations under Article XIII?|Commission on Human Rights|Commission on Audit|House of Representatives alone|Department of Tourism|Article XIII Section 18 gives CHR investigative functions.
Which approach promotes lasting peace?|Dialogue and fair resolution of grievances|Collective punishment|Silencing all disagreement|Discrimination|Peacebuilding addresses conflict through fair and nonviolent means.
Equal treatment regardless of ethnicity exemplifies:|Non-discrimination|Favoritism|Retaliation|Exclusion|Non-discrimination protects equality.
The Universal Declaration of Human Rights was adopted in which year?|1948|1987|1918|2001|The UN General Assembly adopted the UDHR in 1948.''')
rows('environment','''Which law concerns ecological solid waste management?|RA 9003|RA 6713|RA 8749|RA 9275|RA 9003 is the Ecological Solid Waste Management Act.
Which law addresses air pollution?|RA 8749|RA 9003|RA 9275|RA 6713|RA 8749 is the Clean Air Act.
Which law addresses water quality?|RA 9275|RA 8749|RA 6713|RA 9003|RA 9275 is the Clean Water Act.
Which action is waste prevention?|Using a reusable bottle instead of disposable bottles|Burning mixed waste|Dumping trash into rivers|Mixing all refuse|Prevention avoids waste generation.
Which is climate adaptation?|Elevating buildings in flood-prone areas|Replacing coal with solar to reduce emissions|Planting trees solely to absorb carbon|Reducing fossil fuel use|Adaptation reduces vulnerability to impacts.
Which is climate mitigation?|Reducing greenhouse gas emissions|Building flood shelters only|Relocating from floodplains only|Preparing heat alerts only|Mitigation addresses causes of climate change.
What is biodiversity?|Variety of living organisms and ecosystems|Quantity of concrete|Total rainfall only|Amount of plastic produced|Biodiversity encompasses variety of life.
Which constitutional provision recognizes a balanced and healthful ecology?|Article II Section 16|Article III Section 4|Article VI Section 2|Article XI Section 1|Article II Section 16 recognizes this right.
Which practice protects water quality?|Treating wastewater before discharge|Pouring oil into drains|Dumping sewage into streams|Removing all stream vegetation|Treatment reduces pollutants.
Which law concerns climate change policy?|RA 9729|RA 6713|RA 8749|RA 9275|RA 9729 is the Climate Change Act.
Which material is generally suitable for composting?|Fruit peels|Glass shards|Metal cans|Used batteries|Fruit peels are biodegradable organic matter.
What is the best reason to protect watersheds?|They help regulate water supply and quality.|They prevent all earthquakes.|They eliminate the need for sanitation.|They create unlimited minerals.|Watersheds influence water flow and quality.''')
# Numerically generated variations; exact answers independently derived from stated parameters.
def num(t,p,a,e,delta=1,d='Core'):
 a=fractions.Fraction(a); delta=fractions.Fraction(delta)
 def fmt(x): return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
 q(t,p,fmt(a),[fmt(a+delta),fmt(a-delta),fmt(a+2*delta)],e,d)
F=fractions.Fraction
for i in range(45):
 a=i+8;b=i%7+2;c=i%5+2; k=i%4+2
 num('operations',f'Compute {a} + {b} × {c} − {k}.',a+b*c-k,f'Multiply first: {b}×{c}={b*c}. Then {a}+{b*c}−{k}={a+b*c-k}.',2)
 num('operations',f'Compute ({a} − {k}) × {b} + {c}.',(a-k)*b+c,f'Parentheses first: {a-k}; multiply by {b}, then add {c}.',3)
 x=i%9+2;y=i+13
 ans=F(x,y)+F(2,3);num('fractions',f'Compute {x}/{y} + 2/3.',ans,f'Use denominator {3*y}: ({3*x}+{2*y})/{3*y} = {ans}.',F(1,3*y))
 ans=F(x,y)/F(3,5);num('fractions',f'Compute {x}/{y} ÷ 3/5.',ans,f'Multiply by reciprocal 5/3: {5*x}/{3*y} = {ans}.',F(1,3*y),'Stretch')
 base=200+20*i;rate=[5,10,15,20,25,30,35,40,45][i%9];ans=base*rate//100
 num('percent',f'What is {rate}% of {base}?',ans,f'{base} × {rate}/100 = {ans}.',5)
 num('percent',f'A ₱{base} item is discounted by {rate}%. What is its new price in pesos?',base-ans,f'Discount = {ans}. Subtract from {base}: {base-ans}.',10)
 a=i%6+2;b=i%5+3;u=10+i;total=(a+b)*u
 num('ratio',f'Divide {total} in the ratio {a}:{b}. What is the first share?',a*u,f'One part = {total}/({a}+{b}) = {u}. First share = {a*u}.',u)
 a=10+i;b=a+4;c=a+8;num('ratio',f'Find the mean of {a}, {b}, {c}.',b,f'Sum {a+b+c} divided by 3 = {b}.',2)
 a=i+2;b=i%7+2;seq=[a+j*b for j in range(5)];num('sequence',f'Next term: {", ".join(map(str,seq))}, ?',a+5*b,f'Each term increases by {b}. Next = {seq[-1]}+{b}.',b)
 seq=[a+j*j for j in range(5)];num('sequence',f'Next term: {", ".join(map(str,seq))}, ?',a+25,f'The additions are 1, 3, 5, 7; add 9 next.',2,'Stretch')
 x=i+3;m=i%6+2;k=i%11+4;num('algebra',f'Solve for x: {m}x + {k} = {m*x+k}.',x,f'Subtract {k}: {m}x={m*x}. Divide by {m}.',1)
 x=i+8;m=i%3+2;num('algebra',f'Lia is {m} times Jo’s age. Together they are {(m+1)*x} years old. How old is Jo?',x,f'x+{m}x={(m+1)*x}; x={x}.',2)
 speed=40+2*i;mins=[30,60,90,120,150][i%5];dist=F(speed*mins,60);num('rates',f'A vehicle travels at {speed} km/h for {mins} minutes. Distance in km?',dist,f'Time = {mins}/60 hours. Distance = {speed} × {mins}/60 = {dist}.',5)
 a=4+2*i;b=a*2;ans=F(a*b,a+b);num('rates',f'Worker A takes {a} hours and B takes {b} hours for one job. Together, how many hours?',ans,f'Combined rate = 1/{a}+1/{b}; time = reciprocal = {ans}.',F(1,3),'Stretch')
 principal=1000+100*i;r=i%7+2;yr=i%3+1;ans=principal*r*yr//100;num('money',f'Find the simple interest in pesos on ₱{principal} at {r}% annually for {yr} year(s).',ans,f'I=Prt={principal}×{r}/100×{yr}={ans}.',10)
 a=10+i%11;b=a+20;vol=i+2;num('money',f'Mix {vol} L of {a}% solution with {vol} L of {b}% solution. What is the resulting concentration (%)?',a+10,f'Equal volumes give mean ({a}+{b})/2={a+10}%.',5)
 x=40+4*i;y=x+10+2*(i%6);z=x+20
 num('data',f'An office received {x} requests Monday, {y} Tuesday, and {z} Wednesday. How many in total?',x+y+z,f'Add the three values: {x}+{y}+{z}={x+y+z}.',4)
 num('data',f'Applications increased from {x} to {y}. What is the absolute increase?',y-x,f'New minus old = {y}−{x}={y-x}.',2)
 step=i%4+1;start=i%8; seq=[chr(65+start+j*step) for j in range(4)];answer=chr(65+start+4*step);wrong=[chr(65+(start+4*step+j)%26) for j in [1,2,3]]
 # include only unique prompts; letter patterns limited
 p=f'Next letter: {", ".join(seq)}, ?'
 if not any(v['prompt']==p for v in Q):q('patterns',p,answer,wrong,f'Advance {step} alphabet position(s) each time.')
# Distinct additional verbal practice: vocabulary with a context example, not duplicates.
words=[('alleviate','reduce suffering','increase','deny','measure'),('commend','praise','blame','conceal','delay'),('imminent','about to happen','unlikely','past','distant'),('coherent','logically connected','random','silent','illegal'),('frugal','economical','wasteful','reckless','wealthy'),('adverse','unfavorable','pleasant','neutral','usual'),('exempt','free from an obligation','responsible for all costs','late','qualified by age'),('verify','confirm accuracy','invent','hide','guess'),('substantial','considerable','tiny','imaginary','accidental'),('tentative','not final','permanent','proven','careless'),('mandatory','required','optional','rare','unusual'),('discrepancy','difference or inconsistency','agreement','improvement','deadline'),('consecutive','following without interruption','random','simultaneous','separate'),('transparent','open and clear','hidden','complex','fragile'),('mitigate','make less severe','intensify','ignore','delay'),('allocate','assign for a purpose','destroy','borrow','conceal'),('prohibit','forbid','allow','request','approve'),('redundant','unnecessarily repeated','essential','accurate','urgent'),('credible','believable','unlikely','confidential','incomplete'),('detrimental','harmful','beneficial','ordinary','brief'),('intricate','complex','simple','cheap','empty'),('complacent','too self-satisfied','alert','anxious','careful'),('provisional','temporary','permanent','final','unlawful'),('relevant','connected to the matter','unrelated','expensive','rare'),('expedite','speed up','postpone','cancel','complicate'),('reconcile','bring into agreement','separate','reject','erase'),('pertinent','applicable','irrelevant','ancient','uncertain'),('conspicuous','easily noticed','hidden','tiny','ordinary'),('unanimous','agreed by all','divided','uncertain','secret'),('scrupulous','careful about doing right','dishonest','indifferent','careless')]
for w,a,b,c,d in words:q('vocab',f'Choose the meaning of “{w}”.',a,[b,c,d],f'{w.capitalize()} means {a}.')
# Additional agreement contexts, original surface forms with shared rule.
for subj,head in [('The bundle of forms','bundle'),('The box of receipts','box'),('The stack of folders','stack'),('The collection of records','collection'),('The list of names','list'),('The copy of the rules','copy'),('The set of instructions','set'),('The schedule of meetings','schedule'),('The group of volunteers','group'),('The package of supplies','package'),('The summary of results','summary'),('The folder of applications','folder')]:
 q('grammar',f'{subj} ____ on the desk.', 'is',['are','were','have'],f'The head noun {head} is singular, so use is.')
# Vary conditional/symbolic problems with explicit distinct predicates.
for p,r in [('a form is complete','it is accepted'),('a permit is valid','it has a seal'),('a record is final','it is locked'),('a request is urgent','it is flagged'),('a file is archived','it is indexed'),('a member is eligible','the member is registered'),('a report is submitted','it is logged'),('an item is returned','it is inspected'),('a payment is confirmed','a receipt exists'),('an account is active','it has a verified ID'),('a package is dispatched','it is tracked'),('a document is certified','it is stamped')]:
 q('logic',f'Assume: If {p}, then {r}. The consequent is false. What must be true?',f'The statement “{p}” is false.',[f'The statement “{p}” is true.',f'The statement “{r}” is true.','No inference is possible.'], 'Use the contrapositive: if Q is false, P must be false.')
# Arrangement problems: concrete order and every option checked by construction.
for i in range(30):
 names=[f'{x}{i+1}' for x in ['A','B','C','D']];a,b,c,d=names
 q('patterns',f'Four coded files {a}, {b}, {c}, {d} are ordered. {a} precedes {b}; {b} precedes {c}; {d} follows {c}. Which order satisfies all conditions?',f'{a}, {b}, {c}, {d}',[f'{b}, {a}, {c}, {d}',f'{a}, {c}, {b}, {d}',f'{d}, {a}, {b}, {c}'],'Combine the constraints into A < B < C < D.')
# Deduplicate identical prompt strings, ensure all choices are unique and keyed.
assert len({(x['prompt'],tuple(sorted(x['options']))) for x in Q})==len(Q)
assert all(len(set(x['options']))==4 and 0<=x['answer']<4 for x in Q)
for x in Q:x['subject']=next(y['subject'] for y in L if y['id']==x['topic'])
# Additional source links for learner reference.
S=[['2027 CSC exam announcement','https://csc.gov.ph/examination-advisories/examination-announcement-no-06-s-2026-career-service-examination-pen-and-paper-test-for-professional-and-sub-professional-levels-14-march-2027'],['CSC format (2023 guide)','https://www.csc.gov.ph/more-than-400k-to-take-26-march-career-service-exam'],['1987 Constitution','https://lawphil.net/consti/cons1987.html'],['RA 6713','https://lawphil.net/statutes/repacts/ra1989/ra_6713_1989.html'],['RA 9003','https://lawphil.net/statutes/repacts/ra2001/ra_9003_2001.html'],['RA 8749','https://lawphil.net/statutes/repacts/ra1999/ra_8749_1999.html'],['RA 9275','https://lawphil.net/statutes/repacts/ra2004/ra_9275_2004.html'],['RA 9729','https://lawphil.net/statutes/repacts/ra2009/ra_9729_2009.html'],['Universal Declaration of Human Rights','https://www.un.org/en/about-us/universal-declaration-of-human-rights'],['Learning techniques meta-analysis','https://doi.org/10.3389/feduc.2021.581216']]
data=dict(lessons=L,questions=Q,sources=S)
pathlib.Path(__file__).with_name('data.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
print(len(L),len(Q),Counter(q['subject'] for q in Q))
