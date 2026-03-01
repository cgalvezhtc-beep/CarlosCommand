#!/usr/bin/env python3
"""
civics_quiz.py
--------------
US Citizenship Civics Quiz
Based on the 100 official USCIS civics questions.

Run this script by typing in your terminal:
    python civics_quiz.py
"""

import random  # This built-in module lets us pick random items from a list


# =============================================================================
# SECTION 1: THE QUESTION BANK
# =============================================================================
#
# WHAT IS A LIST?
#   A list is an ordered collection of items, written with square brackets [ ].
#   Example: fruits = ["apple", "banana", "cherry"]
#
# WHAT IS A DICTIONARY?
#   A dictionary stores related information together using "key": value pairs,
#   written with curly braces { }.
#   Example: person = {"name": "Alice", "age": 30}
#
# HERE: QUESTIONS is a list of dictionaries. Each dictionary has three keys:
#   "question"       - the question text
#   "answers"        - every acceptable answer (you only need to match ONE)
#   "display_answer" - the nicely-formatted answer shown when you're wrong
#
# NOTE: Questions 20, 23, 43, and 44 from the official USCIS list ask about
#   YOUR specific state (your senators, representative, governor, state capital).
#   These vary by person, so they are not included. Look those up for your state!
#
# =============================================================================

QUESTIONS = [

    # =========================================================================
    # AMERICAN GOVERNMENT — Principles of American Democracy (Q1–Q12)
    # =========================================================================

    {
        "question": "What is the supreme law of the land?",
        "answers": ["the constitution", "constitution"],
        "display_answer": "The Constitution"
    },
    {
        "question": "What does the Constitution do?",
        "answers": [
            "sets up the government", "defines the government",
            "protects basic rights of americans", "protects basic rights"
        ],
        "display_answer": "Sets up the government / Defines the government / Protects basic rights of Americans"
    },
    {
        "question": "The idea of self-government is in the first three words of the "
                    "Constitution. What are these words?",
        "answers": ["we the people"],
        "display_answer": "We the People"
    },
    {
        "question": "What is an amendment?",
        "answers": [
            "a change to the constitution", "an addition to the constitution",
            "a change", "an addition"
        ],
        "display_answer": "A change (or addition) to the Constitution"
    },
    {
        "question": "What do we call the first ten amendments to the Constitution?",
        "answers": ["the bill of rights", "bill of rights"],
        "display_answer": "The Bill of Rights"
    },
    {
        "question": "What is one right or freedom from the First Amendment?",
        "answers": [
            "speech", "religion", "assembly", "press",
            "petition the government", "petition",
            "freedom of speech", "freedom of religion",
            "freedom of assembly", "freedom of the press"
        ],
        "display_answer": "Speech / Religion / Assembly / Press / Petition the government (any one)"
    },
    {
        "question": "How many amendments does the Constitution have?",
        "answers": ["27", "twenty-seven", "twenty seven"],
        "display_answer": "27"
    },
    {
        "question": "What did the Declaration of Independence do?",
        "answers": [
            "announced our independence from great britain",
            "declared our independence from great britain",
            "said that the united states is free from great britain",
            "announced our independence", "declared our independence",
            "declared independence"
        ],
        "display_answer": "Announced / declared our independence from Great Britain"
    },
    {
        "question": "What are two rights in the Declaration of Independence?",
        "answers": [
            "life and liberty", "liberty and the pursuit of happiness",
            "life and the pursuit of happiness",
            "life, liberty, and the pursuit of happiness",
            "life", "liberty", "pursuit of happiness"
        ],
        "display_answer": "Life / Liberty / Pursuit of happiness (name any two)"
    },
    {
        "question": "What is freedom of religion?",
        "answers": [
            "you can practice any religion",
            "you can practice any religion or not practice a religion",
            "practice any religion", "freedom to practice any religion",
            "not practice a religion"
        ],
        "display_answer": "You can practice any religion, or not practice a religion."
    },
    {
        "question": "What is the economic system in the United States?",
        "answers": [
            "capitalist economy", "market economy", "capitalism",
            "free market", "capitalist", "market"
        ],
        "display_answer": "Capitalist economy / Market economy"
    },
    {
        "question": 'What is the "rule of law"?',
        "answers": [
            "everyone must follow the law", "leaders must obey the law",
            "government must obey the law", "no one is above the law",
            "everyone follows the law"
        ],
        "display_answer": "Everyone must follow the law. No one is above the law."
    },

    # =========================================================================
    # AMERICAN GOVERNMENT — System of Government (Q13–Q57)
    # =========================================================================

    {
        "question": "Name one branch or part of the government.",
        "answers": [
            "congress", "legislative", "president", "executive",
            "the courts", "judicial", "courts"
        ],
        "display_answer": "Congress (legislative) / President (executive) / The courts (judicial)"
    },
    {
        "question": "What stops one branch of government from becoming too powerful?",
        "answers": ["checks and balances", "separation of powers"],
        "display_answer": "Checks and balances / Separation of powers"
    },
    {
        "question": "Who is in charge of the executive branch?",
        "answers": ["the president", "president"],
        "display_answer": "The President"
    },
    {
        "question": "Who makes federal laws?",
        "answers": [
            "congress", "senate and house",
            "senate and house of representatives",
            "the legislature", "u.s. legislature", "national legislature",
            "the senate and house", "senate and the house"
        ],
        "display_answer": "Congress / Senate and House of Representatives"
    },
    {
        "question": "What are the two parts of the U.S. Congress?",
        "answers": [
            "the senate and house of representatives",
            "senate and house",
            "the senate and the house"
        ],
        "display_answer": "The Senate and House of Representatives"
    },
    {
        "question": "How many U.S. Senators are there?",
        "answers": ["100", "one hundred"],
        "display_answer": "100"
    },
    {
        "question": "We elect a U.S. Senator for how many years?",
        "answers": ["6", "six"],
        "display_answer": "6 years"
    },
    {
        "question": "The House of Representatives has how many voting members?",
        "answers": ["435", "four hundred thirty-five", "four hundred and thirty-five"],
        "display_answer": "435"
    },
    {
        "question": "We elect a U.S. Representative for how many years?",
        "answers": ["2", "two"],
        "display_answer": "2 years"
    },
    {
        "question": "Who does a U.S. Senator represent?",
        "answers": [
            "all people of the state", "all citizens of the state",
            "everyone in the state", "the people of the state",
            "the state", "citizens of the state"
        ],
        "display_answer": "All people of the state"
    },
    {
        "question": "Why do some states have more Representatives than other states?",
        "answers": [
            "because of the state's population", "because they have more people",
            "because some states have more people", "population",
            "the state's population", "more people", "state population"
        ],
        "display_answer": "Because of the state's population (more people = more representatives)"
    },
    {
        "question": "We elect a President for how many years?",
        "answers": ["4", "four"],
        "display_answer": "4 years"
    },
    {
        "question": "In what month do we vote for President?",
        "answers": ["november"],
        "display_answer": "November"
    },
    {
        "question": "What is the name of the President of the United States now?",
        "answers": ["donald trump", "trump", "donald j. trump", "donald j trump"],
        "display_answer": "Donald Trump (as of January 2025)"
    },
    {
        "question": "What is the name of the Vice President of the United States now?",
        "answers": ["jd vance", "j.d. vance", "james vance", "vance", "james david vance"],
        "display_answer": "JD Vance (as of January 2025)"
    },
    {
        "question": "If the President can no longer serve, who becomes President?",
        "answers": ["the vice president", "vice president"],
        "display_answer": "The Vice President"
    },
    {
        "question": "If both the President and the Vice President can no longer serve, "
                    "who becomes President?",
        "answers": ["the speaker of the house", "speaker of the house", "the speaker"],
        "display_answer": "The Speaker of the House"
    },
    {
        "question": "Who is the Commander in Chief of the military?",
        "answers": ["the president", "president"],
        "display_answer": "The President"
    },
    {
        "question": "Who signs bills to become laws?",
        "answers": ["the president", "president"],
        "display_answer": "The President"
    },
    {
        "question": "Who vetoes bills?",
        "answers": ["the president", "president"],
        "display_answer": "The President"
    },
    {
        "question": "What does the President's Cabinet do?",
        "answers": [
            "advises the president", "gives advice to the president",
            "advisor to the president", "advisors to the president",
            "advise the president"
        ],
        "display_answer": "Advises the President"
    },
    {
        "question": "What are two Cabinet-level positions?",
        "answers": [
            "secretary of agriculture", "secretary of commerce",
            "secretary of defense", "secretary of education",
            "secretary of energy",
            "secretary of health and human services",
            "secretary of homeland security",
            "secretary of housing and urban development",
            "secretary of the interior", "secretary of labor",
            "secretary of state", "secretary of transportation",
            "secretary of the treasury", "secretary of veterans affairs",
            "attorney general", "vice president"
        ],
        "display_answer": "Any two of: Secretary of State, Secretary of Defense, "
                          "Attorney General, Vice President, etc."
    },
    {
        "question": "What does the judicial branch do?",
        "answers": [
            "reviews laws", "explains laws", "resolves disputes",
            "decides if a law goes against the constitution",
            "interprets laws", "interprets the constitution",
            "decides if laws are constitutional"
        ],
        "display_answer": "Reviews/explains laws, resolves disputes, decides if a law is constitutional"
    },
    {
        "question": "What is the highest court in the United States?",
        "answers": ["the supreme court", "supreme court"],
        "display_answer": "The Supreme Court"
    },
    {
        "question": "How many justices are on the Supreme Court?",
        "answers": ["nine", "9"],
        "display_answer": "9"
    },
    {
        "question": "Who is the Chief Justice of the United States now?",
        "answers": [
            "john roberts", "john g. roberts", "john g roberts",
            "roberts", "john g. roberts jr"
        ],
        "display_answer": "John Roberts (John G. Roberts, Jr.)"
    },
    {
        "question": "Under our Constitution, some powers belong to the federal government. "
                    "What is one power of the federal government?",
        "answers": [
            "to print money", "print money", "to declare war", "declare war",
            "to create an army", "create an army",
            "to make treaties", "make treaties"
        ],
        "display_answer": "To print money / To declare war / To create an army / To make treaties"
    },
    {
        "question": "Under our Constitution, some powers belong to the states. "
                    "What is one power of the states?",
        "answers": [
            "provide schooling and education", "provide education", "education",
            "provide protection", "police", "provide safety", "fire departments",
            "give a driver's license", "driver's license", "zoning",
            "zoning and land use", "approve zoning"
        ],
        "display_answer": "Provide education / Police protection / Give driver's licenses / Approve zoning"
    },
    {
        "question": "What are the two major political parties in the United States?",
        "answers": [
            "democratic and republican", "republican and democratic",
            "the democratic party and the republican party",
            "democrats and republicans"
        ],
        "display_answer": "Democratic and Republican"
    },
    {
        "question": "What is the political party of the President now?",
        "answers": ["republican", "the republican party", "republican party"],
        "display_answer": "Republican (President Trump's party)"
    },
    {
        "question": "What is the name of the Speaker of the House of Representatives now?",
        "answers": ["mike johnson", "michael johnson", "johnson"],
        "display_answer": "Mike Johnson (as of 2025)"
    },
    {
        "question": "There are four amendments to the Constitution about who can vote. "
                    "Describe one of them.",
        "answers": [
            "citizens eighteen and older can vote",
            "18 and older can vote",
            "you don't have to pay a poll tax to vote",
            "no poll tax",
            "any citizen can vote",
            "women and men can vote", "women can vote",
            "a male citizen of any race can vote", "any race can vote",
            "citizens 18 and older can vote", "18 years old"
        ],
        "display_answer": "Citizens 18+ can vote / No poll tax / Any citizen can vote / "
                          "Women can vote / Citizens of any race can vote"
    },
    {
        "question": "What is one responsibility that is only for United States citizens?",
        "answers": [
            "serve on a jury", "jury duty", "vote in a federal election",
            "vote", "jury"
        ],
        "display_answer": "Serve on a jury / Vote in a federal election"
    },
    {
        "question": "Name one right only for United States citizens.",
        "answers": [
            "vote in a federal election", "vote", "run for federal office",
            "run for office"
        ],
        "display_answer": "Vote in a federal election / Run for federal office"
    },
    {
        "question": "What are two rights of everyone living in the United States?",
        "answers": [
            "freedom of expression", "freedom of speech", "freedom of assembly",
            "freedom to petition the government", "freedom of religion",
            "the right to bear arms", "right to bear arms", "bear arms"
        ],
        "display_answer": "Freedom of expression / Speech / Assembly / Petition / "
                          "Religion / Right to bear arms (any two)"
    },
    {
        "question": "What do we show loyalty to when we say the Pledge of Allegiance?",
        "answers": [
            "the united states", "the flag",
            "the united states and the flag",
            "united states", "flag", "the american flag"
        ],
        "display_answer": "The United States / The flag"
    },
    {
        "question": "What is one promise you make when you become a United States citizen?",
        "answers": [
            "give up loyalty to other countries",
            "defend the constitution",
            "obey the laws of the united states",
            "serve in the u.s. military",
            "be loyal to the united states",
            "serve the nation",
            "renounce foreign allegiance",
            "give up foreign allegiance"
        ],
        "display_answer": "Give up loyalty to other countries / Defend the Constitution / "
                          "Obey U.S. laws / Be loyal to the U.S."
    },
    {
        "question": "How old do citizens have to be to vote for President?",
        "answers": ["18", "eighteen", "18 and older", "eighteen and older", "18 years old"],
        "display_answer": "18 years old (and older)"
    },
    {
        "question": "What are two ways that Americans can participate in their democracy?",
        "answers": [
            "vote", "join a political party", "help with a campaign",
            "join a civic group", "join a community group",
            "call senators and representatives", "run for office",
            "write to a newspaper", "contact elected officials"
        ],
        "display_answer": "Vote / Join a political party / Run for office / "
                          "Join a civic group / Contact your representatives"
    },
    {
        "question": "When is the last day you can send in federal income tax forms?",
        "answers": ["april 15", "april 15th"],
        "display_answer": "April 15"
    },
    {
        "question": "When must all men register for the Selective Service?",
        "answers": [
            "at age 18", "between 18 and 26", "18", "eighteen",
            "at eighteen", "at age eighteen", "between eighteen and twenty-six"
        ],
        "display_answer": "At age 18 / Between ages 18 and 26"
    },

    # =========================================================================
    # AMERICAN HISTORY — Colonial Period and Independence (Q58–Q70)
    # =========================================================================

    {
        "question": "What is one reason colonists came to America?",
        "answers": [
            "freedom", "political liberty", "religious freedom",
            "economic opportunity", "practice their religion",
            "escape persecution", "opportunity", "liberty"
        ],
        "display_answer": "Freedom / Political liberty / Religious freedom / "
                          "Economic opportunity / Escape persecution"
    },
    {
        "question": "Who lived in America before the Europeans arrived?",
        "answers": [
            "american indians", "native americans", "indians",
            "indigenous people", "indigenous americans"
        ],
        "display_answer": "American Indians / Native Americans"
    },
    {
        "question": "What group of people was taken to America and sold as slaves?",
        "answers": ["africans", "people from africa", "african people"],
        "display_answer": "Africans / People from Africa"
    },
    {
        "question": "Why did the colonists fight the British?",
        "answers": [
            "because of high taxes", "taxation without representation",
            "the british army stayed in their houses", "quartering",
            "they didn't have self-government", "no self-government",
            "high taxes", "taxes", "no representation"
        ],
        "display_answer": "High taxes (taxation without representation) / "
                          "No self-government / British soldiers quartered in homes"
    },
    {
        "question": "Who wrote the Declaration of Independence?",
        "answers": ["jefferson", "thomas jefferson"],
        "display_answer": "Thomas Jefferson"
    },
    {
        "question": "When was the Declaration of Independence adopted?",
        "answers": [
            "july 4, 1776", "july 4th 1776", "july fourth 1776",
            "1776", "july 4 1776"
        ],
        "display_answer": "July 4, 1776"
    },
    {
        "question": "There were 13 original states. Name three.",
        "answers": [
            "new hampshire", "massachusetts", "rhode island", "connecticut",
            "new york", "new jersey", "pennsylvania", "delaware",
            "maryland", "virginia", "north carolina", "south carolina", "georgia"
        ],
        "display_answer": "NH, MA, RI, CT, NY, NJ, PA, DE, MD, VA, NC, SC, GA (name any three)"
    },
    {
        "question": "What happened at the Constitutional Convention?",
        "answers": [
            "the constitution was written",
            "the founding fathers wrote the constitution",
            "they wrote the constitution", "constitution was written",
            "wrote the constitution"
        ],
        "display_answer": "The Constitution was written."
    },
    {
        "question": "When was the Constitution written?",
        "answers": ["1787"],
        "display_answer": "1787"
    },
    {
        "question": "The Federalist Papers supported the passage of the U.S. Constitution. "
                    "Name one of the writers.",
        "answers": [
            "madison", "james madison", "hamilton", "alexander hamilton",
            "john jay", "jay", "publius"
        ],
        "display_answer": "James Madison / Alexander Hamilton / John Jay (Publius)"
    },
    {
        "question": "What is one thing Benjamin Franklin is famous for?",
        "answers": [
            "u.s. diplomat", "diplomat",
            "oldest member of the constitutional convention",
            "first postmaster general", "postmaster general",
            "poor richard's almanac", "poor richard",
            "discovered electricity", "electricity", "bifocals",
            "started the first free libraries", "free libraries", "libraries"
        ],
        "display_answer": "U.S. diplomat / Oldest Constitutional Convention member / "
                          "First Postmaster General / Poor Richard's Almanac / Started free libraries"
    },
    {
        "question": 'Who is the "Father of Our Country"?',
        "answers": ["george washington", "washington"],
        "display_answer": "George Washington"
    },
    {
        "question": "Who was the first President?",
        "answers": ["george washington", "washington"],
        "display_answer": "George Washington"
    },

    # =========================================================================
    # AMERICAN HISTORY — 1800s (Q71–Q77)
    # =========================================================================

    {
        "question": "What territory did the United States buy from France in 1803?",
        "answers": [
            "the louisiana territory", "louisiana", "louisiana territory",
            "louisiana purchase"
        ],
        "display_answer": "The Louisiana Territory (Louisiana Purchase)"
    },
    {
        "question": "Name one war fought by the United States in the 1800s.",
        "answers": [
            "war of 1812", "mexican-american war", "mexican american war",
            "civil war", "spanish-american war", "spanish american war",
            "the civil war", "the war of 1812"
        ],
        "display_answer": "War of 1812 / Mexican-American War / Civil War / Spanish-American War"
    },
    {
        "question": "Name the U.S. war between the North and the South.",
        "answers": [
            "the civil war", "civil war", "the war between the states",
            "war between the states"
        ],
        "display_answer": "The Civil War / The War Between the States"
    },
    {
        "question": "Name one problem that led to the Civil War.",
        "answers": [
            "slavery", "economic reasons", "states' rights", "states rights",
            "economics", "economy"
        ],
        "display_answer": "Slavery / Economic reasons / States' rights"
    },
    {
        "question": "What was one important thing that Abraham Lincoln did?",
        "answers": [
            "freed the slaves", "emancipation proclamation",
            "saved the union", "preserved the union",
            "led the united states during the civil war",
            "led the country during the civil war",
            "signed the emancipation proclamation"
        ],
        "display_answer": "Freed the slaves (Emancipation Proclamation) / "
                          "Saved the Union / Led the U.S. during the Civil War"
    },
    {
        "question": "What did the Emancipation Proclamation do?",
        "answers": [
            "freed the slaves", "freed slaves in the confederacy",
            "freed slaves in the confederate states",
            "freed slaves in most southern states",
            "freed african americans", "ended slavery in the south"
        ],
        "display_answer": "Freed the slaves (in Confederate/Southern states)"
    },
    {
        "question": "What did Susan B. Anthony do?",
        "answers": [
            "fought for women's rights", "fought for civil rights",
            "women's rights", "civil rights",
            "women's suffrage", "suffrage", "right to vote for women"
        ],
        "display_answer": "Fought for women's rights / Women's suffrage"
    },

    # =========================================================================
    # AMERICAN HISTORY — Recent History and Other Important Events (Q78–Q87)
    # =========================================================================

    {
        "question": "Name one war fought by the United States in the 1900s.",
        "answers": [
            "world war i", "world war 1", "world war ii", "world war 2",
            "korean war", "vietnam war", "persian gulf war", "gulf war",
            "wwi", "wwii", "the first world war", "the second world war"
        ],
        "display_answer": "World War I / World War II / Korean War / Vietnam War / (Persian) Gulf War"
    },
    {
        "question": "Who was President during World War I?",
        "answers": ["woodrow wilson", "wilson"],
        "display_answer": "Woodrow Wilson"
    },
    {
        "question": "Who was President during the Great Depression and World War II?",
        "answers": [
            "franklin roosevelt", "franklin d. roosevelt", "fdr",
            "roosevelt", "franklin delano roosevelt"
        ],
        "display_answer": "Franklin Roosevelt (FDR)"
    },
    {
        "question": "Who did the United States fight in World War II?",
        "answers": [
            "japan, germany, and italy", "germany, japan, and italy",
            "japan and germany", "germany and japan",
            "the axis powers", "japan", "germany", "italy"
        ],
        "display_answer": "Japan, Germany, and Italy"
    },
    {
        "question": "Before he was President, Eisenhower was a general. What war was he in?",
        "answers": ["world war ii", "world war 2", "the second world war", "wwii"],
        "display_answer": "World War II"
    },
    {
        "question": "During the Cold War, what was the main concern of the United States?",
        "answers": ["communism", "the spread of communism", "communist expansion"],
        "display_answer": "Communism"
    },
    {
        "question": "What movement tried to end racial discrimination?",
        "answers": [
            "civil rights movement", "the civil rights movement", "civil rights"
        ],
        "display_answer": "The Civil Rights Movement"
    },
    {
        "question": "What did Martin Luther King, Jr. do?",
        "answers": [
            "fought for civil rights", "worked for equality for all americans",
            "civil rights leader", "fought for equality", "civil rights"
        ],
        "display_answer": "Fought for civil rights / Worked for equality for all Americans"
    },
    {
        "question": "What major event happened on September 11, 2001, in the United States?",
        "answers": [
            "terrorists attacked the united states", "terrorist attacks",
            "9/11", "terrorists attacked", "the 9/11 attacks"
        ],
        "display_answer": "Terrorists attacked the United States (9/11)"
    },
    {
        "question": "Name one American Indian tribe in the United States.",
        "answers": [
            "cherokee", "navajo", "sioux", "chippewa", "choctaw", "pueblo",
            "apache", "iroquois", "creek", "blackfeet", "seminole", "cheyenne",
            "arawak", "shawnee", "mohegan", "huron", "oneida", "lakota",
            "crow", "teton", "hopi", "inuit"
        ],
        "display_answer": "Cherokee, Navajo, Sioux, Apache, Iroquois, Seminole, and many more"
    },

    # =========================================================================
    # INTEGRATED CIVICS — Geography (Q88–Q95)
    # =========================================================================

    {
        "question": "Name one of the two longest rivers in the United States.",
        "answers": ["missouri river", "missouri", "mississippi river", "mississippi"],
        "display_answer": "Missouri River / Mississippi River"
    },
    {
        "question": "What ocean is on the West Coast of the United States?",
        "answers": ["pacific ocean", "pacific", "the pacific ocean", "the pacific"],
        "display_answer": "Pacific Ocean"
    },
    {
        "question": "What ocean is on the East Coast of the United States?",
        "answers": ["atlantic ocean", "atlantic", "the atlantic ocean", "the atlantic"],
        "display_answer": "Atlantic Ocean"
    },
    {
        "question": "Name one U.S. territory.",
        "answers": [
            "puerto rico", "u.s. virgin islands", "virgin islands",
            "american samoa", "northern mariana islands", "guam"
        ],
        "display_answer": "Puerto Rico / U.S. Virgin Islands / American Samoa / "
                          "Northern Mariana Islands / Guam"
    },
    {
        "question": "Name one state that borders Canada.",
        "answers": [
            "maine", "new hampshire", "vermont", "new york", "pennsylvania",
            "ohio", "michigan", "minnesota", "north dakota", "montana",
            "idaho", "washington", "alaska"
        ],
        "display_answer": "Maine, NH, VT, NY, PA, OH, MI, MN, ND, MT, ID, WA, or Alaska"
    },
    {
        "question": "Name one state that borders Mexico.",
        "answers": ["california", "arizona", "new mexico", "texas"],
        "display_answer": "California / Arizona / New Mexico / Texas"
    },
    {
        "question": "What is the capital of the United States?",
        "answers": [
            "washington, d.c.", "washington dc", "washington d.c.",
            "washington", "d.c.", "dc"
        ],
        "display_answer": "Washington, D.C."
    },
    {
        "question": "Where is the Statue of Liberty?",
        "answers": [
            "new york harbor", "liberty island", "new york", "new jersey",
            "near new york city", "new york city"
        ],
        "display_answer": "New York (Harbor) / Liberty Island"
    },

    # =========================================================================
    # INTEGRATED CIVICS — Symbols (Q96–Q98)
    # =========================================================================

    {
        "question": "Why does the flag have 13 stripes?",
        "answers": [
            "because there were 13 original colonies", "13 original colonies",
            "thirteen original colonies",
            "the stripes represent the original colonies",
            "represent the original colonies", "original colonies", "13 colonies"
        ],
        "display_answer": "Because there were 13 original colonies"
    },
    {
        "question": "Why does the flag have 50 stars?",
        "answers": [
            "because there is one star for each state", "one star for each state",
            "each star represents a state", "because there are 50 states",
            "50 states", "fifty states", "one for each state"
        ],
        "display_answer": "One star for each state (50 states)"
    },
    {
        "question": "What is the name of the national anthem?",
        "answers": [
            "the star-spangled banner", "star-spangled banner",
            "the star spangled banner", "star spangled banner"
        ],
        "display_answer": "The Star-Spangled Banner"
    },

    # =========================================================================
    # INTEGRATED CIVICS — Holidays (Q99–Q100)
    # =========================================================================

    {
        "question": "When do we celebrate Independence Day?",
        "answers": [
            "july 4", "july 4th", "july fourth", "the fourth of july",
            "fourth of july"
        ],
        "display_answer": "July 4"
    },
    {
        "question": "Name two national U.S. holidays.",
        "answers": [
            "new year's day", "new years day",
            "martin luther king jr day", "mlk day",
            "presidents day", "memorial day", "independence day",
            "labor day", "columbus day", "veterans day", "thanksgiving",
            "christmas", "july 4", "fourth of july"
        ],
        "display_answer": "New Year's Day / MLK Day / Presidents' Day / Memorial Day / "
                          "Independence Day / Labor Day / Veterans Day / Thanksgiving / Christmas"
    },

]  # End of QUESTIONS list


# =============================================================================
# SECTION 2: ANSWER CHECKING
# =============================================================================
#
# WHAT IS A FUNCTION?
#   A function is a reusable block of code that does a specific job.
#   You define it once with "def", then call it by name whenever you need it.
#   Functions can accept inputs (called "parameters") and return outputs.
#
# =============================================================================

def normalize(text):
    """
    Clean up a piece of text so answers can be compared fairly.

    For example:
        "The Constitution" -> "constitution"   (lowercase, removed "The ")
        "  Jefferson  "    -> "jefferson"       (stripped spaces)

    Parameters:
        text (str): The text to clean up.

    Returns:
        str: The cleaned-up text.
    """
    # .lower() converts every letter to lowercase
    # .strip() removes any spaces at the start and end of the string
    text = text.lower().strip()

    # Remove common leading articles so "the constitution" and "constitution" match
    for article in ["the ", "a ", "an "]:
        if text.startswith(article):
            # text[len(article):] means "give me everything AFTER this article"
            text = text[len(article):]
            break  # Stop checking once we've removed one article

    return text


def check_answer(user_answer, correct_answers):
    """
    Compare the user's typed answer against all acceptable correct answers.

    This is flexible — it handles:
      - Different capitalization ("jefferson" vs "Jefferson")
      - Leading articles ("the Civil War" vs "Civil War")
      - Short answers that are contained in a longer answer
        (e.g., "Washington" matches "George Washington")

    Parameters:
        user_answer (str): What the user typed.
        correct_answers (list): All acceptable answers for this question.

    Returns:
        bool: True if the answer is correct, False otherwise.
    """
    # If the user typed nothing at all, it's wrong
    if not user_answer.strip():
        return False

    # Normalize the user's answer once
    user_norm = normalize(user_answer)

    # Check the user's answer against each acceptable answer
    for answer in correct_answers:
        answer_norm = normalize(answer)

        # 1. Exact match after normalization
        if user_norm == answer_norm:
            return True

        # 2. User's answer contains the key phrase
        #    e.g., user types "we the people of the united states"
        #    correct answer is "we the people" — still counts!
        if answer_norm in user_norm and len(answer_norm) > 2:
            return True

        # 3. User typed a valid short form of a longer answer
        #    e.g., user types "washington", correct answer is "george washington"
        #    (require at least 4 characters to avoid false matches on short words)
        if user_norm in answer_norm and len(user_norm) >= 4:
            return True

    # If we got through all answers without a match, it's wrong
    return False


# =============================================================================
# SECTION 3: DISPLAY HELPERS
# =============================================================================
#
# These small functions handle printing formatted text to the screen.
# Separating them keeps the main quiz code clean and easy to read.
#
# =============================================================================

def print_header():
    """Print the welcome banner at the start of the quiz."""
    print()
    print("=" * 58)
    print("        US CITIZENSHIP CIVICS QUIZ")
    print("      Official USCIS 100 Civics Questions")
    print("=" * 58)
    print()
    print("  - You will be asked 10 random questions.")
    print("  - Type any ONE acceptable answer and press ENTER.")
    print("  - Spelling doesn't have to be perfect.")
    print()


def print_separator():
    """Print a line of dashes between questions."""
    print()
    print("-" * 58)


def get_result_message(score):
    """
    Return an encouraging message based on the final score.

    Parameters:
        score (int): How many questions the user got right (0–10).

    Returns:
        str: An encouraging message.
    """
    # "if/elif/else" is like a chain of decisions:
    # Python checks each condition in order and runs the first one that is True.
    if score == 10:
        return "Perfect score! You're ready for the big day!"
    elif score >= 8:
        return "Excellent! You're very well prepared!"
    elif score >= 6:
        return "Good effort! Keep studying and you'll get there!"
    elif score >= 4:
        return "Keep practicing — you're making real progress!"
    else:
        return "Don't give up! Review the answers and try again."


# =============================================================================
# SECTION 4: THE MAIN QUIZ LOOP
# =============================================================================
#
# This is the heart of the program. It:
#   1. Picks 10 random questions from the full list
#   2. Asks them one by one
#   3. Checks each answer
#   4. Shows feedback (right/wrong + the correct answer)
#   5. Keeps a running score
#   6. Shows the final result and offers to play again
#
# =============================================================================

def run_quiz():
    """Run one full session of the civics quiz (10 random questions)."""

    print_header()

    # random.sample(population, k) picks k unique items from a list at random.
    # This gives us 10 different questions — no repeats in a single session.
    selected_questions = random.sample(QUESTIONS, 10)

    score = 0  # Start the score counter at zero

    # "enumerate" gives us both the index number AND the item as we loop.
    # "start=1" makes the count start at 1 instead of 0 (more human-friendly).
    for question_number, question_data in enumerate(selected_questions, start=1):

        print_separator()

        # f-strings (f"...") let you embed variables directly inside text.
        # {question_number} gets replaced with the actual number.
        print(f"  Question {question_number} of 10")
        print()
        print(f"  {question_data['question']}")
        print()

        # input() pauses the program and waits for the user to type something.
        # .strip() removes any accidental spaces before/after their answer.
        # "try/except" handles the case where the user presses Ctrl+C to quit.
        try:
            user_answer = input("  Your answer: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Quiz cancelled. Goodbye!")
            return

        # Call our check_answer function to see if the user got it right
        is_correct = check_answer(user_answer, question_data["answers"])

        print()

        if is_correct:
            score += 1  # score += 1 is a shortcut for: score = score + 1
            print("  CORRECT!")
        else:
            print("  Not quite.")
            print(f"  Correct answer: {question_data['display_answer']}")

        # Show the running score after each question
        print()
        print(f"  Score so far: {score}/{question_number}")

    # -------------------------------------------------------------------------
    # Final Score Summary
    # -------------------------------------------------------------------------
    print()
    print("=" * 58)
    print(f"  FINAL SCORE: {score} out of 10")
    print()
    print(f"  {get_result_message(score)}")
    print("=" * 58)
    print()

    # Ask if the user wants to play again
    # This "while True" loop keeps asking until it gets a valid answer.
    while True:
        try:
            again = input("  Play again? (yes / no): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n  Goodbye!")
            break

        if again in ("yes", "y"):
            run_quiz()  # Call run_quiz() again to start a new session
            break
        elif again in ("no", "n"):
            print()
            print("  Good luck on your citizenship interview!")
            print("  Goodbye!")
            print()
            break
        else:
            print("  Please type 'yes' or 'no'.")


# =============================================================================
# SECTION 5: PROGRAM ENTRY POINT
# =============================================================================
#
# In Python, every file can be run directly OR imported by another file.
# This special "if" block only runs when you execute THIS file directly
# (e.g., "python civics_quiz.py"). If another file imported this one,
# run_quiz() would NOT auto-start — which is good practice.
#
# Think of it as the "start here" sign for your program.
#
# =============================================================================

if __name__ == "__main__":
    run_quiz()
