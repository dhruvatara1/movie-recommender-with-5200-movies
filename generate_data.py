"""Generate 5000+ movie dataset for the recommender system."""
import csv, random, os

random.seed(42)

GENRES = ["Action","Adventure","Animation","Comedy","Crime","Documentary",
    "Drama","Family","Fantasy","History","Horror","Music","Mystery",
    "Romance","Science Fiction","Thriller","War","Western"]

ACTORS = [
    "Tom Hanks","Leonardo DiCaprio","Brad Pitt","Morgan Freeman","Robert Downey Jr.",
    "Scarlett Johansson","Chris Evans","Natalie Portman","Denzel Washington",
    "Meryl Streep","Christian Bale","Anne Hathaway","Matt Damon","Cate Blanchett",
    "Samuel L. Jackson","Emma Stone","Ryan Gosling","Jennifer Lawrence",
    "Keanu Reeves","Margot Robbie","Will Smith","Jake Gyllenhaal","Amy Adams",
    "Tom Cruise","Charlize Theron","Joaquin Phoenix","Viola Davis","Benedict Cumberbatch",
    "Zendaya","Timothee Chalamet","Florence Pugh","Oscar Isaac","Chris Hemsworth",
    "Gal Gadot","Michael B. Jordan","Saoirse Ronan","Adam Driver","Lupita Nyong'o",
    "Robert Pattinson","Anya Taylor-Joy","Pedro Pascal","Jason Momoa","Sandra Bullock",
    "Hugh Jackman","Idris Elba","Rachel McAdams","Paul Rudd","Emily Blunt"
]

DIRECTORS = [
    "Christopher Nolan","Steven Spielberg","Martin Scorsese","Quentin Tarantino",
    "Denis Villeneuve","Ridley Scott","James Cameron","David Fincher",
    "Wes Anderson","Greta Gerwig","Jordan Peele","Chloe Zhao",
    "Alfonso Cuaron","Guillermo del Toro","Bong Joon-ho","Kathryn Bigelow",
    "Spike Lee","Sofia Coppola","Barry Jenkins","Taika Waititi"
]

KEYWORDS_MAP = {
    "Action": ["explosion","chase","fight","battle","hero","mission","weapon","rescue","combat","showdown"],
    "Adventure": ["quest","journey","treasure","exploration","discovery","expedition","survival","map","island","ancient"],
    "Animation": ["animated","colorful","magical","friendship","imagination","cartoon","whimsical","fairy tale","creature","enchanted"],
    "Comedy": ["funny","hilarious","misunderstanding","prank","awkward","wedding","reunion","road trip","party","chaos"],
    "Crime": ["heist","detective","murder","investigation","gang","corruption","betrayal","evidence","suspect","undercover"],
    "Documentary": ["real story","investigation","biography","history","interview","footage","truth","expose","chronicle","testimony"],
    "Drama": ["emotional","family","struggle","redemption","sacrifice","loss","relationship","conflict","growth","destiny"],
    "Family": ["children","adventure","lesson","friendship","magic","pet","school","holiday","dream","wonder"],
    "Fantasy": ["magic","dragon","wizard","kingdom","prophecy","enchanted","realm","sorcery","quest","mythical"],
    "History": ["war","revolution","empire","king","battle","era","civilization","legacy","conquest","dynasty"],
    "Horror": ["haunted","ghost","demon","curse","terror","nightmare","dark","evil","supernatural","fear"],
    "Music": ["singer","band","concert","melody","fame","stage","rhythm","passion","talent","performance"],
    "Mystery": ["clue","disappearance","secret","puzzle","detective","twist","hidden","enigma","suspicion","revelation"],
    "Romance": ["love","heart","passion","couple","wedding","reunion","soulmate","kiss","devotion","desire"],
    "Science Fiction": ["space","alien","future","robot","technology","dystopia","time travel","galaxy","experiment","AI"],
    "Thriller": ["suspense","danger","conspiracy","escape","pursuit","tension","hostage","spy","paranoia","countdown"],
    "War": ["soldier","battlefield","sacrifice","regiment","freedom","invasion","resistance","honor","trench","allies"],
    "Western": ["cowboy","frontier","outlaw","sheriff","duel","ranch","gold","desert","bandit","saloon"],
}

PLOT_TEMPLATES = [
    "A {adj} {role} must {action} before {threat} destroys everything they love. Set in {setting}, this {genre_lower} tale explores {theme}.",
    "When {event} strikes {setting}, a {adj} {role} embarks on a {adj2} journey to {action}. Along the way, they discover {theme}.",
    "In {setting}, {role} finds themselves caught between {threat} and {theme}. With time running out, they must {action} or face the consequences.",
    "{role} has always known {theme}. But when {event} changes everything, they must {action} in a {adj} {genre_lower} that will keep you on the edge.",
    "After {event}, a {adj} {role} in {setting} uncovers a secret about {theme}. Now they must {action} before {threat} catches up.",
    "This {adj} {genre_lower} follows {role} through {setting} as they struggle with {theme} while trying to {action} against all odds.",
    "A {adj2} story of {theme} unfolds when {role} in {setting} decides to {action}, not knowing that {threat} awaits around every corner.",
    "Set against the backdrop of {setting}, {role} faces {threat} head on. This {adj} {genre_lower} is a tale of {theme} and the courage to {action}.",
]

ADJS = ["thrilling","captivating","gripping","stunning","powerful","riveting","haunting","mesmerizing","intense","brilliant",
    "compelling","unforgettable","breathtaking","extraordinary","remarkable","provocative","enthralling","electrifying"]
ROLES = ["detective","scientist","soldier","teacher","musician","doctor","journalist","pilot","archaeologist","lawyer",
    "spy","astronaut","chef","athlete","artist","programmer","philosopher","rebel","explorer","inventor"]
ACTIONS = ["save the world","uncover the truth","find a way home","stop the villain","protect their family",
    "solve the mystery","escape the trap","confront their past","lead a revolution","break the code",
    "find the artifact","rescue the hostages","expose the conspiracy","cross enemy lines","forge an alliance"]
THREATS = ["a powerful enemy","a deadly virus","an ancient curse","a corrupt government","a natural disaster",
    "a shadowy organization","a ticking bomb","dark forces","a ruthless tyrant","an alien invasion"]
SETTINGS = ["modern-day New York","post-apocalyptic Earth","1920s Paris","feudal Japan","Victorian London",
    "the Amazon rainforest","a space station orbiting Mars","war-torn Europe","a small coastal town",
    "the American frontier","ancient Egypt","a futuristic megacity","the Scottish Highlands",
    "Cold War Berlin","a remote mountain village","the deep ocean","a desert kingdom","prohibition-era Chicago"]
THEMES = ["love and sacrifice","the meaning of justice","the power of redemption","the cost of ambition",
    "the bonds of family","freedom versus security","the nature of truth","courage in darkness",
    "identity and belonging","the weight of legacy"]
EVENTS = ["a mysterious disappearance","a catastrophic accident","an unexpected betrayal","a shocking revelation",
    "a strange encounter","a devastating loss","a sudden war","a forbidden discovery","a coded message arrives",
    "a long-lost relative appears"]

TITLE_PATTERNS = [
    "The {noun} of {place}","Beyond the {noun}","{adj_title} {noun}","The Last {role_title}",
    "{noun}: {subtitle}","Into the {noun}","The {noun} Protocol","Under {adj_title} Skies",
    "{place} {noun}","Rise of the {noun}","The {adj_title} {role_title}","Shadow of {noun}",
    "Operation {noun}","The {noun} Code","Whispers of {place}","Edge of {noun}",
    "{noun} Falls","The {role_title}'s {noun}","Dark {noun}","Crimson {noun}",
    "Lost in {place}","The {noun} Conspiracy","Echoes of {noun}","Burning {noun}",
    "{adj_title} Waters","The Silent {noun}","Broken {noun}","Phantom {noun}",
    "Cold {noun}","Iron {noun}","Golden {noun}","Midnight {noun}",
    "Hollow {noun}","Shattered {noun}","Frozen {noun}","Savage {noun}",
]
NOUNS = ["Shadow","Storm","Crown","Legacy","Horizon","Echo","Tide","Flame","Veil","Fortress",
    "Oracle","Cipher","Requiem","Exodus","Genesis","Paradox","Nexus","Catalyst","Labyrinth","Meridian",
    "Dawn","Dusk","Abyss","Reckoning","Vendetta","Empire","Dominion","Pulse","Fracture","Silence",
    "Ashes","Thunder","Oath","Verdict","Mirage","Specter","Haven","Inferno","Obsidian","Zenith"]
PLACES = ["Avalon","Blackwood","Cairo","Dresden","Elysium","Florence","Gotham","Havana",
    "Istanbul","Jakarta","Kyoto","Lima","Marrakech","Naples","Oslo","Prague",
    "Quito","Rome","Seville","Tokyo","Vienna","Warsaw","Zurich","Athens"]
SUBTITLES = ["Redemption","Resurrection","Reckoning","Retaliation","Revolution","Retribution",
    "Revelations","Resurgence","Reborn","Legacy","Origins","Awakening","Unleashed","Unchained"]
ADJ_TITLES = ["Crimson","Eternal","Silent","Savage","Broken","Frozen","Burning","Hidden",
    "Twisted","Fallen","Wild","Shattered","Dark","Deep","Sacred","Bitter","Hollow","Stark"]
ROLE_TITLES = ["Knight","Prophet","Guardian","Warrior","Outcast","Wanderer","Hunter","Seeker",
    "Sentinel","Nomad","Survivor","Ranger","Captain","Agent","Phantom","Watcher"]

PREFIXES = ["","The ","A ","Final ","Last ","First ","New ","Old "]
SUFFIXES_NUM = ["","II","III","IV","V","VI","VII","VIII"]

def gen_title(idx):
    pat = random.choice(TITLE_PATTERNS)
    t = pat.format(
        noun=random.choice(NOUNS), place=random.choice(PLACES),
        adj_title=random.choice(ADJ_TITLES), role_title=random.choice(ROLE_TITLES),
        subtitle=random.choice(SUBTITLES)
    )
    # Add variety via year suffix for collision avoidance
    if idx > 2000:
        t = t + " " + random.choice(SUFFIXES_NUM[1:])
    return t

def gen_overview(genres):
    g = genres[0] if genres else "Drama"
    template = random.choice(PLOT_TEMPLATES)
    return template.format(
        adj=random.choice(ADJS), adj2=random.choice(ADJS),
        role=random.choice(ROLES), action=random.choice(ACTIONS),
        threat=random.choice(THREATS), setting=random.choice(SETTINGS),
        genre_lower=g.lower(), theme=random.choice(THEMES),
        event=random.choice(EVENTS)
    )

# Curated real movies with accurate data
REAL_MOVIES = [
    ("The Shawshank Redemption",["Drama"],"Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.","Tim Robbins Morgan Freeman","Frank Darabont",9.3,1994),
    ("The Godfather",["Crime","Drama"],"The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant youngest son.","Marlon Brando Al Pacino","Francis Ford Coppola",9.2,1972),
    ("The Dark Knight",["Action","Crime","Drama"],"When the menace known as the Joker wreaks havoc and chaos on Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.","Christian Bale Heath Ledger","Christopher Nolan",9.0,2008),
    ("Inception",["Action","Adventure","Science Fiction"],"A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into the mind of a CEO.","Leonardo DiCaprio Tom Hardy","Christopher Nolan",8.8,2010),
    ("The Matrix",["Action","Science Fiction"],"A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.","Keanu Reeves Laurence Fishburne","The Wachowskis",8.7,1999),
    ("Interstellar",["Adventure","Drama","Science Fiction"],"A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival as Earth becomes uninhabitable.","Matthew McConaughey Anne Hathaway","Christopher Nolan",8.6,2014),
    ("Fight Club",["Drama"],"An insomniac office worker and a devil-may-care soap maker form an underground fight club that evolves into much more than either of them ever imagined.","Brad Pitt Edward Norton","David Fincher",8.8,1999),
    ("Pulp Fiction",["Crime","Drama"],"The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.","John Travolta Samuel L. Jackson","Quentin Tarantino",8.9,1994),
    ("Forrest Gump",["Drama","Romance"],"The presidencies of Kennedy and Johnson, the Vietnam War, the Watergate scandal and other historical events unfold from the perspective of an Alabama man with an IQ of 75.","Tom Hanks Robin Wright","Robert Zemeckis",8.8,1994),
    ("The Lord of the Rings: The Fellowship of the Ring",["Adventure","Fantasy"],"A meek Hobbit from the Shire and eight companions set out on a journey to destroy the powerful One Ring and save Middle-earth from the Dark Lord Sauron.","Elijah Wood Ian McKellen","Peter Jackson",8.8,2001),
    ("The Lord of the Rings: The Return of the King",["Adventure","Fantasy"],"Gandalf and Aragorn lead the World of Men against Sauron's army to draw his gaze from Frodo and Sam as they approach Mount Doom with the One Ring.","Elijah Wood Viggo Mortensen","Peter Jackson",8.9,2003),
    ("The Lord of the Rings: The Two Towers",["Adventure","Fantasy"],"While Frodo and Sam edge closer to Mordor with the help of the shifty Gollum, the divided fellowship makes a stand against Sauron's new ally, Saruman.","Elijah Wood Ian McKellen","Peter Jackson",8.7,2002),
    ("Goodfellas",["Crime","Drama"],"The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners.","Robert De Niro Ray Liotta","Martin Scorsese",8.7,1990),
    ("Star Wars: Episode IV - A New Hope",["Action","Adventure","Fantasy","Science Fiction"],"Luke Skywalker joins forces with a Jedi Knight, a cocky pilot, a Wookiee and two droids to save the galaxy from the Empire's world-destroying battle station.","Mark Hamill Harrison Ford","George Lucas",8.6,1977),
    ("Star Wars: Episode V - The Empire Strikes Back",["Action","Adventure","Fantasy","Science Fiction"],"After the Rebels are brutally overpowered by the Empire, Luke Skywalker begins Jedi training with Yoda while his friends are pursued across the galaxy.","Mark Hamill Harrison Ford","Irvin Kershner",8.7,1980),
    ("The Silence of the Lambs",["Crime","Drama","Thriller"],"A young FBI cadet must receive the help of an incarcerated and manipulative cannibal killer to help catch another serial killer.","Jodie Foster Anthony Hopkins","Jonathan Demme",8.6,1991),
    ("Schindler's List",["Drama","History","War"],"In German-occupied Poland during World War II, industrialist Oskar Schindler gradually becomes concerned for his Jewish workforce after witnessing their persecution.","Liam Neeson Ralph Fiennes","Steven Spielberg",8.9,1993),
    ("Saving Private Ryan",["Drama","War"],"Following the Normandy Landings, a group of U.S. soldiers go behind enemy lines to retrieve a paratrooper whose brothers have been killed in action.","Tom Hanks Matt Damon","Steven Spielberg",8.6,1998),
    ("The Green Mile",["Crime","Drama","Fantasy"],"The lives of guards on Death Row are affected by one of their charges: a black man accused of child murder and rape, yet who has a mysterious gift.","Tom Hanks Michael Clarke Duncan","Frank Darabont",8.6,1999),
    ("Gladiator",["Action","Adventure","Drama"],"A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family and sent him into slavery.","Russell Crowe Joaquin Phoenix","Ridley Scott",8.5,2000),
    ("The Departed",["Crime","Drama","Thriller"],"An undercover cop and a mole in the police attempt to identify each other while infiltrating an Irish gang in South Boston.","Leonardo DiCaprio Matt Damon","Martin Scorsese",8.5,2006),
    ("Whiplash",["Drama","Music"],"A promising young drummer enrolls at a cut-throat music conservatory where his dreams of greatness are mentored by an instructor who will stop at nothing.","Miles Teller J.K. Simmons","Damien Chazelle",8.5,2014),
    ("The Prestige",["Drama","Mystery","Science Fiction","Thriller"],"After a tragic accident, two stage magicians in 1890s London engage in a battle to create the ultimate illusion while sacrificing everything.","Christian Bale Hugh Jackman","Christopher Nolan",8.5,2006),
    ("Django Unchained",["Drama","Western"],"With the help of a German bounty-hunter, a freed slave sets out to rescue his wife from a brutal plantation owner in the Deep South.","Jamie Foxx Christoph Waltz","Quentin Tarantino",8.4,2012),
    ("Joker",["Crime","Drama","Thriller"],"In Gotham City, mentally troubled comedian Arthur Fleck is disregarded and mistreated by society. He then embarks on a downward spiral of revolution and bloody crime.","Joaquin Phoenix Robert De Niro","Todd Phillips",8.4,2019),
    ("Avengers: Endgame",["Action","Adventure","Science Fiction"],"After the devastating events of Infinity War, the Avengers assemble once more to reverse Thanos' actions and restore balance to the universe.","Robert Downey Jr. Chris Evans","Anthony Russo Joe Russo",8.4,2019),
    ("Avengers: Infinity War",["Action","Adventure","Science Fiction"],"The Avengers and their allies must be willing to sacrifice all in an attempt to defeat the powerful Thanos before his blitz of devastation ends the universe.","Robert Downey Jr. Chris Hemsworth","Anthony Russo Joe Russo",8.4,2018),
    ("The Lion King",["Animation","Adventure","Drama","Family"],"Lion prince Simba and his father are targeted by his bitter uncle, who wants to ascend the throne himself.","Matthew Broderick Jeremy Irons","Roger Allers Rob Minkoff",8.5,1994),
    ("Spirited Away",["Animation","Family","Fantasy"],"During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits.","Rumi Hiiragi Miyu Irino","Hayao Miyazaki",8.6,2001),
    ("Parasite",["Comedy","Drama","Thriller"],"Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan.","Song Kang-ho Lee Sun-kyun","Bong Joon-ho",8.6,2019),
    ("Back to the Future",["Adventure","Comedy","Science Fiction"],"Marty McFly, a 17-year-old high school student, is accidentally sent thirty years into the past in a time-traveling DeLorean invented by his close friend.","Michael J. Fox Christopher Lloyd","Robert Zemeckis",8.5,1985),
    ("The Truman Show",["Comedy","Drama"],"An insurance salesman discovers his whole life is actually a reality TV show and begins to question everything about his existence.","Jim Carrey Ed Harris","Peter Weir",8.2,1998),
    ("Toy Story",["Animation","Adventure","Comedy","Family"],"A cowboy doll is profoundly threatened and jealous when a new spaceman figure supplants him as a top toy in a boy's room.","Tom Hanks Tim Allen","John Lasseter",8.3,1995),
    ("WALL-E",["Animation","Family","Science Fiction"],"In the distant future, a small waste-collecting robot inadvertently embarks on a space journey that will ultimately decide the fate of mankind.","Ben Burtt Elissa Knight","Andrew Stanton",8.4,2008),
    ("Up",["Animation","Adventure","Comedy","Family"],"78-year-old Carl Fredricksen travels to Paradise Falls in his house equipped with balloons, inadvertently taking a young wilderness explorer along.","Edward Asner Jordan Nagai","Pete Docter",8.3,2009),
    ("Coco",["Animation","Adventure","Family","Fantasy","Music"],"Aspiring musician Miguel, confronted with his family's ban on music, enters the Land of the Dead to find his great-great-grandfather, a legendary singer.","Anthony Gonzalez Gael Garcia Bernal","Lee Unkrich",8.4,2017),
    ("The Grand Budapest Hotel",["Adventure","Comedy","Crime"],"A writer encounters the owner of an aging high-class hotel, who tells him of his early years serving as a lobby boy.","Ralph Fiennes Tony Revolori","Wes Anderson",8.1,2014),
    ("Mad Max: Fury Road",["Action","Adventure","Science Fiction"],"In a post-apocalyptic wasteland, a woman rebels against a tyrannical ruler in search of her homeland with the aid of a drifting loner.","Tom Hardy Charlize Theron","George Miller",8.1,2015),
    ("Get Out",["Horror","Mystery","Thriller"],"A young African-American visits his white girlfriend's parents for the weekend, where his simmering uneasiness about their reception of him eventually reaches a boiling point.","Daniel Kaluuya Allison Williams","Jordan Peele",7.7,2017),
    ("La La Land",["Comedy","Drama","Music","Romance"],"While navigating their careers in Los Angeles, a pianist and an actress fall in love while attempting to reconcile their aspirations for the future.","Ryan Gosling Emma Stone","Damien Chazelle",8.0,2016),
    ("Blade Runner 2049",["Drama","Mystery","Science Fiction","Thriller"],"Young Blade Runner K's discovery of a long-buried secret leads him on a quest to find Rick Deckard, a former Blade Runner who has been missing for thirty years.","Ryan Gosling Harrison Ford","Denis Villeneuve",8.0,2017),
    ("Dune",["Adventure","Drama","Science Fiction"],"A noble family becomes embroiled in a war for control over the galaxy's most valuable asset while its heir becomes troubled by visions of a dark future.","Timothee Chalamet Zendaya","Denis Villeneuve",8.0,2021),
    ("Everything Everywhere All at Once",["Action","Adventure","Comedy","Science Fiction"],"An aging Chinese immigrant is swept up in an insane adventure where she alone can save what's important to her by connecting with the lives she could have led.","Michelle Yeoh Ke Huy Quan","Daniel Kwan Daniel Scheinert",8.0,2022),
    ("No Country for Old Men",["Crime","Drama","Thriller"],"Violence and mayhem ensue after a hunter stumbles upon a drug deal gone wrong and more than two million dollars in cash near the Rio Grande.","Javier Bardem Josh Brolin","Joel Coen Ethan Coen",8.2,2007),
    ("There Will Be Blood",["Drama"],"A story of family, religion, hatred, oil and madness, focusing on a turn-of-the-century prospector in the early days of the business.","Daniel Day-Lewis Paul Dano","Paul Thomas Anderson",8.2,2007),
    ("Titanic",["Drama","Romance"],"A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard the luxurious ill-fated R.M.S. Titanic.","Leonardo DiCaprio Kate Winslet","James Cameron",7.9,1997),
    ("Jurassic Park",["Action","Adventure","Science Fiction"],"A pragmatic paleontologist visiting an almost complete theme park is tasked with protecting a couple of kids after a power failure causes the park's cloned dinosaurs to run loose.","Sam Neill Laura Dern","Steven Spielberg",8.1,1993),
    ("The Social Network",["Drama"],"As Harvard student Mark Zuckerberg creates the social networking site that would become known as Facebook, he is sued by the twins who claimed he stole their idea.","Jesse Eisenberg Andrew Garfield","David Fincher",7.8,2010),
    ("Gone Girl",["Drama","Mystery","Thriller"],"With his wife's disappearance having become the focus of an intense media circus, a man sees the spotlight turned on him when it's suspected he may not be innocent.","Ben Affleck Rosamund Pike","David Fincher",8.1,2014),
    ("Alien",["Horror","Science Fiction"],"After investigating a mysterious transmission of unknown origin, the crew of a commercial spacecraft encounters a deadly lifeform.","Sigourney Weaver Tom Skerritt","Ridley Scott",8.5,1979),
    ("Aliens",["Action","Adventure","Science Fiction"],"Ellen Ripley is rescued by a deep salvage team after being in hypersleep for 57 years. The moon that the original Nostromo visited has been colonized, but contact is lost.","Sigourney Weaver Michael Biehn","James Cameron",8.4,1986),
    ("Terminator 2: Judgment Day",["Action","Science Fiction"],"A cyborg, identical to the one who failed to kill Sarah Connor, must now protect her teenage son from a more advanced and powerful cyborg.","Arnold Schwarzenegger Linda Hamilton","James Cameron",8.6,1991),
    ("The Shining",["Drama","Horror"],"A family heads to an isolated hotel for the winter where a sinister presence influences the father into violence, while his psychic son sees horrific forebodings.","Jack Nicholson Shelley Duvall","Stanley Kubrick",8.4,1980),
    ("Psycho",["Horror","Mystery","Thriller"],"A Phoenix secretary embezzles forty thousand dollars from her employer's client, goes on the run, and checks into a remote motel run by a young man under the domination of his mother.","Anthony Perkins Janet Leigh","Alfred Hitchcock",8.5,1960),
    ("Se7en",["Crime","Mystery","Thriller"],"Two detectives, a rookie and a veteran, hunt a serial killer who uses the seven deadly sins as his motives.","Brad Pitt Morgan Freeman","David Fincher",8.6,1995),
    ("The Usual Suspects",["Crime","Mystery","Thriller"],"A sole survivor tells of the twistedly intricate events leading up to a horrific gun battle on a boat, which began when five criminals met at a seemingly random police lineup.","Kevin Spacey Gabriel Byrne","Bryan Singer",8.5,1995),
    ("American Beauty",["Drama"],"A sexually frustrated suburban father has a mid-life crisis after becoming infatuated with his daughter's best friend.","Kevin Spacey Annette Bening","Sam Mendes",8.4,1999),
    ("Memento",["Mystery","Thriller"],"A man with short-term memory loss attempts to track down his wife's murderer using notes and tattoos as clues.","Guy Pearce Carrie-Anne Moss","Christopher Nolan",8.4,2000),
    ("Catch Me If You Can",["Crime","Drama"],"Barely 21 yet tried as an adult, a brilliant con artist successfully impersonated a doctor, lawyer, and airline pilot, forging checks worth millions.","Leonardo DiCaprio Tom Hanks","Steven Spielberg",8.1,2002),
    ("Kill Bill: Vol. 1",["Action","Crime"],"After awakening from a four-year coma, a former assassin wreaks vengeance on the team of assassins who betrayed her.","Uma Thurman Lucy Liu","Quentin Tarantino",8.2,2003),
    ("Eternal Sunshine of the Spotless Mind",["Drama","Romance","Science Fiction"],"When their relationship turns sour, a couple undergoes a medical procedure to have each other erased from their memories.","Jim Carrey Kate Winslet","Michel Gondry",8.3,2004),
    ("The Incredibles",["Action","Adventure","Animation","Family"],"A family of undercover superheroes, while trying to live the quiet suburban life, are forced into action to save the world.","Craig T. Nelson Holly Hunter","Brad Bird",8.0,2004),
    ("Batman Begins",["Action","Crime","Drama"],"After witnessing his parents' death, Bruce Wayne travels the world, training to become a symbol of justice and fight Gotham's crime.","Christian Bale Michael Caine","Christopher Nolan",8.3,2005),
    ("Ratatouille",["Animation","Comedy","Family","Fantasy"],"A rat who can cook makes an unusual alliance with a young kitchen worker at a famous Paris restaurant.","Patton Oswalt Lou Romano","Brad Bird",8.1,2007),
    ("Iron Man",["Action","Adventure","Science Fiction"],"After being held captive, billionaire engineer Tony Stark creates a unique weaponized suit of armor to fight evil.","Robert Downey Jr. Gwyneth Paltrow","Jon Favreau",7.9,2008),
    ("The Dark Knight Rises",["Action","Crime","Drama"],"Eight years after the Joker's reign of anarchy, Batman must return to defend Gotham from the cunning Bane.","Christian Bale Tom Hardy","Christopher Nolan",8.4,2012),
    ("Gravity",["Drama","Science Fiction","Thriller"],"Two astronauts work together to survive after an accident leaves them stranded in space.","Sandra Bullock George Clooney","Alfonso Cuaron",7.7,2013),
    ("The Revenant",["Adventure","Drama","Western"],"A frontiersman on a fur trading expedition in the 1820s fights for survival after being mauled by a bear and left for dead by members of his own hunting team.","Leonardo DiCaprio Tom Hardy","Alejandro Gonzalez Inarritu",8.0,2015),
    ("Arrival",["Drama","Mystery","Science Fiction"],"A linguist works with the military to communicate with alien lifeforms after twelve mysterious spacecraft appear around the world.","Amy Adams Jeremy Renner","Denis Villeneuve",7.9,2016),
    ("Dunkirk",["Action","Drama","History","War"],"Allied soldiers from Belgium, the British Commonwealth and Empire, and France are surrounded by the German Army and evacuated during a fierce battle in World War II.","Fionn Whitehead Tom Hardy","Christopher Nolan",7.8,2017),
    ("Spider-Man: Into the Spider-Verse",["Action","Adventure","Animation","Comedy","Science Fiction"],"Teen Miles Morales becomes the Spider-Man of his reality and crosses paths with five counterparts from other dimensions to stop a threat for all realities.","Shameik Moore Jake Johnson","Bob Persichetti Peter Ramsey",8.4,2018),
    ("1917",["Drama","War"],"Two young British soldiers during World War I are given a seemingly impossible mission to deliver a message that will stop a deadly attack.","George MacKay Dean-Charles Chapman","Sam Mendes",8.3,2019),
    ("Knives Out",["Comedy","Crime","Drama","Mystery"],"A detective investigates the death of a patriarch of an eccentric, combative family when everyone is a suspect.","Daniel Craig Chris Evans","Rian Johnson",7.9,2019),
    ("Soul",["Animation","Adventure","Comedy","Family","Fantasy"],"A musician who has lost his passion for music is transported out of his body and must find his way back with the help of an infant soul learning about herself.","Jamie Foxx Tina Fey","Pete Docter",8.1,2020),
    ("Tenet",["Action","Science Fiction","Thriller"],"Armed with only one word, a protagonist journeys through a twilight world of international espionage on a mission that will unfold in something beyond time.","John David Washington Robert Pattinson","Christopher Nolan",7.3,2020),
    ("The Batman",["Action","Crime","Drama"],"When a sadistic serial killer begins murdering key political figures in Gotham, Batman is forced to investigate the city's hidden corruption.","Robert Pattinson Zoe Kravitz","Matt Reeves",7.8,2022),
    ("Oppenheimer",["Drama","History","Thriller"],"The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb during World War II.","Cillian Murphy Emily Blunt","Christopher Nolan",8.5,2023),
    ("Barbie",["Adventure","Comedy","Fantasy"],"Barbie and Ken are having the time of their lives in the colorful and seemingly perfect world of Barbie Land until they get a chance to go to the real world.","Margot Robbie Ryan Gosling","Greta Gerwig",7.0,2023),
    ("John Wick",["Action","Crime","Thriller"],"An ex-hitman comes out of retirement to track down the gangsters that killed his dog and stole his car.","Keanu Reeves Michael Nyqvist","Chad Stahelski",7.4,2014),
    ("The Hunger Games",["Action","Adventure","Science Fiction"],"Katniss Everdeen voluntarily takes her younger sister's place in the Hunger Games, a competition where teenagers fight to the death on live television.","Jennifer Lawrence Josh Hutcherson","Gary Ross",7.2,2012),
    ("Harry Potter and the Sorcerer's Stone",["Adventure","Family","Fantasy"],"An orphaned boy enrolls in a school of wizardry, where he learns the truth about himself, his family and the terrible evil that haunts the magical world.","Daniel Radcliffe Rupert Grint","Chris Columbus",7.6,2001),
    ("Harry Potter and the Prisoner of Azkaban",["Adventure","Family","Fantasy"],"Harry Potter, Ron and Hermione return to Hogwarts School of Witchcraft and Wizardry for their third year of study, where they delve into the mystery of an escaped prisoner.","Daniel Radcliffe Emma Watson","Alfonso Cuaron",7.9,2004),
    ("The Avengers",["Action","Adventure","Science Fiction"],"Earth's mightiest heroes must come together and learn to fight as a team to stop the mischievous Loki and his alien army from enslaving humanity.","Robert Downey Jr. Chris Evans","Joss Whedon",8.0,2012),
    ("Guardians of the Galaxy",["Action","Adventure","Comedy","Science Fiction"],"A group of intergalactic criminals must pull together to stop a fanatical warrior from taking control of the universe.","Chris Pratt Zoe Saldana","James Gunn",8.0,2014),
    ("Black Panther",["Action","Adventure","Science Fiction"],"T'Challa, heir to the hidden but advanced kingdom of Wakanda, must step forward to lead his people into a new future and confront a challenger from his country's past.","Chadwick Boseman Michael B. Jordan","Ryan Coogler",7.3,2018),
    ("Inside Out",["Animation","Comedy","Drama","Family"],"After young Riley is uprooted from her Midwest life and moved to San Francisco, her emotions conflict on how best to navigate a new city, house, and school.","Amy Poehler Phyllis Smith","Pete Docter",8.1,2015),
    ("Finding Nemo",["Animation","Adventure","Comedy","Family"],"After his son is captured in the Great Barrier Reef and taken to Sydney, a timid clownfish sets out on a journey to bring him home.","Albert Brooks Ellen DeGeneres","Andrew Stanton",8.2,2003),
    ("Shutter Island",["Mystery","Thriller"],"In 1954, a U.S. Marshal investigates the disappearance of a murderer who escaped from a hospital for the criminally insane.","Leonardo DiCaprio Mark Ruffalo","Martin Scorsese",8.2,2010),
    ("Inglourious Basterds",["Adventure","Drama","War"],"In Nazi-occupied France during World War II, a plan to assassinate Nazi leaders by a group of Jewish U.S. soldiers coincides with a theatre owner's vengeful plans.","Brad Pitt Christoph Waltz","Quentin Tarantino",8.3,2009),
    ("The Wolf of Wall Street",["Comedy","Crime","Drama"],"Based on the true story of Jordan Belfort, from his rise to a wealthy stock-broker living the high life to his fall involving crime and corruption.","Leonardo DiCaprio Jonah Hill","Martin Scorsese",8.2,2013),
    ("Moonlight",["Drama"],"A young African-American man grapples with his identity and sexuality while experiencing the everyday struggles of childhood, adolescence, and burgeoning adulthood.","Mahershala Ali Trevante Rhodes","Barry Jenkins",7.4,2016),
    ("A Quiet Place",["Drama","Horror","Science Fiction"],"In a post-apocalyptic world, a family is forced to live in silence while hiding from monsters with ultra-sensitive hearing.","Emily Blunt John Krasinski","John Krasinski",7.5,2018),
    ("The Shape of Water",["Drama","Fantasy","Romance"],"At a top secret research facility in the 1960s, a lonely janitor forms a unique relationship with an amphibious creature that is being held in captivity.","Sally Hawkins Michael Shannon","Guillermo del Toro",7.3,2017),
    ("Birdman",["Comedy","Drama"],"A washed-up superhero actor attempts to revive his fading career by writing, directing, and starring in a Broadway adaptation.","Michael Keaton Edward Norton","Alejandro Gonzalez Inarritu",7.7,2014),
    ("12 Years a Slave",["Drama","History"],"In the antebellum United States, Solomon Northup, a free black man from upstate New York, is abducted and sold into slavery.","Chiwetel Ejiofor Michael Fassbender","Steve McQueen",8.1,2013),
    ("Casino Royale",["Action","Adventure","Thriller"],"Armed with a license to kill, Secret Agent James Bond sets out on his first mission as 007 to defeat a private banker funding terrorists in a high-stakes game of poker.","Daniel Craig Eva Green","Martin Campbell",8.0,2006),
    ("Sicario",["Action","Crime","Drama","Thriller"],"An idealistic FBI agent is enlisted by a government task force to aid in the escalating war against drugs at the border between the U.S. and Mexico.","Emily Blunt Benicio del Toro","Denis Villeneuve",7.6,2015),
    ("Nightcrawler",["Crime","Drama","Thriller"],"When Louis Bloom, a con man desperate for work, muscles into the world of LA crime journalism, he blurs the line between observer and participant.","Jake Gyllenhaal Rene Russo","Dan Gilroy",7.9,2014),
    ("Ex Machina",["Drama","Mystery","Science Fiction","Thriller"],"A young programmer is selected to participate in a ground-breaking experiment in synthetic intelligence by evaluating the human qualities of a highly advanced humanoid AI.","Domhnall Gleeson Alicia Vikander","Alex Garland",7.7,2014),
    ("Her",["Drama","Romance","Science Fiction"],"In a near future, a lonely writer develops an unlikely relationship with an operating system designed to meet his every need.","Joaquin Phoenix Scarlett Johansson","Spike Jonze",8.0,2013),
    ("The Grand Budapest Hotel",["Adventure","Comedy","Crime"],"A writer encounters the owner of an aging high-class hotel, who tells him of his early years serving as a lobby boy in the hotel's glorious years.","Ralph Fiennes Tony Revolori","Wes Anderson",8.1,2014),
    ("Prisoners",["Crime","Drama","Mystery","Thriller"],"When Keller Dover's daughter and her friend go missing, he takes matters into his own hands as the police pursue multiple leads.","Hugh Jackman Jake Gyllenhaal","Denis Villeneuve",8.1,2013),
    ("Zodiac",["Crime","Drama","Mystery","Thriller"],"Between 1968 and 1983, a San Francisco cartoonist becomes an amateur detective obsessed with tracking down the Zodiac Killer.","Jake Gyllenhaal Robert Downey Jr.","David Fincher",7.7,2007),
    ("The Martian",["Adventure","Drama","Science Fiction"],"An astronaut becomes stranded on Mars after his team assume him dead, and must rely on his ingenuity to find a way to signal to Earth that he is alive.","Matt Damon Jessica Chastain","Ridley Scott",8.0,2015),
    ("Edge of Tomorrow",["Action","Adventure","Science Fiction"],"A soldier fighting aliens gets to relive the same day over and over again, getting better each time.","Tom Cruise Emily Blunt","Doug Liman",7.9,2014),
    ("Hereditary",["Drama","Horror","Mystery"],"A grieving family is haunted by tragic and disturbing occurrences after their secretive grandmother passes away.","Toni Collette Alex Wolff","Ari Aster",7.3,2018),
    ("Midsommar",["Drama","Horror","Mystery"],"A couple travels to Northern Europe to visit a rural hometown's fabled mid-summer festival, but what begins as an idyllic retreat quickly devolves into an increasingly violent and bizarre competition.","Florence Pugh Jack Reynor","Ari Aster",7.1,2019),
    ("Jaws",["Adventure","Thriller"],"When a killer shark unleashes chaos on a beach community off Cape Cod, a local sheriff, a marine biologist, and an old seafarer must hunt the beast down.","Roy Scheider Robert Shaw","Steven Spielberg",8.1,1975),
    ("Rocky",["Drama"],"A small-time Philadelphia boxer gets a supremely rare chance to fight the world heavyweight champion in a bout in which he strives to go the distance.","Sylvester Stallone Talia Shire","John G. Avildsen",8.1,1976),
    ("Reservoir Dogs",["Crime","Thriller"],"When a simple jewelry heist goes terribly wrong, the surviving criminals begin to suspect that one of them is a police informant.","Harvey Keitel Tim Roth","Quentin Tarantino",8.3,1992),
    ("The Sixth Sense",["Drama","Mystery","Thriller"],"A frightened, withdrawn Philadelphia boy who communicates with spirits seeks the help of a disheartened child psychologist.","Bruce Willis Haley Joel Osment","M. Night Shyamalan",8.1,1999),
    ("A Beautiful Mind",["Drama"],"After John Nash, a brilliant but asocial mathematician, accepts secret work in cryptography, his life takes a turn for the nightmarish.","Russell Crowe Jennifer Connelly","Ron Howard",8.2,2001),
    ("Children of Men",["Drama","Science Fiction","Thriller"],"In 2027, in a chaotic world where women are somehow infertile, a former activist agrees to help transport a miraculously pregnant woman to a sanctuary at sea.","Clive Owen Julianne Moore","Alfonso Cuaron",7.9,2006),
    ("District 9",["Action","Science Fiction","Thriller"],"Violence ensues after an idealistic humanitarian worker is infected by biotechnology from stranded combative combative aliens.","Sharlto Copley David James","Neill Blomkamp",7.9,2009),
    ("Snowpiercer",["Action","Drama","Science Fiction"],"In a future where a failed climate experiment has killed all life except for the survivors aboard the Snowpiercer, a class system emerges.","Chris Evans Song Kang-ho","Bong Joon-ho",7.1,2013),
    ("The Lighthouse",["Drama","Fantasy","Horror","Mystery"],"Two lighthouse keepers try to maintain their sanity while living on a remote and mysterious New England island in the 1890s.","Robert Pattinson Willem Dafoe","Robert Eggers",7.5,2019),
    ("Uncut Gems",["Crime","Drama","Thriller"],"A charismatic New York City jeweler always on the lookout for the next big score makes a series of high-stakes bets that could lead to the windfall of a lifetime.","Adam Sandler Julia Fox","Josh Safdie Benny Safdie",7.4,2019),
    ("Portrait of a Lady on Fire",["Drama","Romance"],"On an isolated island in Brittany at the end of the eighteenth century, a female painter is obliged to paint a wedding portrait of a young woman.","Noemie Merlant Adele Haenel","Celine Sciamma",8.1,2019),
    ("Ford v Ferrari",["Action","Drama"],"American automotive designer Carroll Shelby and fearless British race car driver Ken Miles battle corporate interference to build a revolutionary vehicle for Ford Motor Company.","Matt Damon Christian Bale","James Mangold",8.1,2019),
    ("Puss in Boots: The Last Wish",["Animation","Adventure","Comedy","Family","Fantasy"],"Puss in Boots discovers that his passion for adventure has taken its toll: he has burned through eight of his nine lives. Puss sets out on an epic journey to find the mythical Last Wish.","Antonio Banderas Salma Hayek","Joel Crawford",8.0,2022),
    ("Top Gun: Maverick",["Action","Drama"],"After more than thirty years of service as a top naval aviator, Pete Mitchell is called to train a group of graduates for a specialized mission.","Tom Cruise Miles Teller","Joseph Kosinski",8.3,2022),
    ("The Whale",["Drama"],"A reclusive English teacher suffering from severe obesity attempts to reconnect with his estranged teenage daughter for one last chance at redemption.","Brendan Fraser Sadie Sink","Darren Aronofsky",7.7,2022),
    ("Glass Onion",["Comedy","Crime","Mystery"],"Famed Southern detective Benoit Blanc travels to Greece for his latest case as he peels back the layers of a mystery involving a tech billionaire and his friends.","Daniel Craig Edward Norton","Rian Johnson",7.1,2022),
]

def generate_movies():
    os.makedirs("data", exist_ok=True)

    movies = []
    used_titles = set()

    # Add real movies first
    for title, genres, overview, cast, director, rating, year in REAL_MOVIES:
        if title not in used_titles:
            keywords = []
            for g in genres:
                if g in KEYWORDS_MAP:
                    keywords.extend(random.sample(KEYWORDS_MAP[g], min(3, len(KEYWORDS_MAP[g]))))
            movies.append({
                "id": len(movies) + 1,
                "title": title,
                "overview": overview,
                "genres": "|".join(genres),
                "keywords": "|".join(keywords),
                "cast": cast,
                "director": director,
                "vote_average": rating,
                "release_year": year,
                "poster_path": ""
            })
            used_titles.add(title)

    # Generate synthetic movies to reach 5000+
    target = 5200
    attempts = 0
    while len(movies) < target and attempts < target * 5:
        attempts += 1
        title = gen_title(len(movies))
        if title in used_titles:
            continue
        used_titles.add(title)

        num_genres = random.choices([1, 2, 3], weights=[30, 50, 20])[0]
        genres = random.sample(GENRES, num_genres)
        overview = gen_overview(genres)

        keywords = []
        for g in genres:
            if g in KEYWORDS_MAP:
                keywords.extend(random.sample(KEYWORDS_MAP[g], min(3, len(KEYWORDS_MAP[g]))))

        cast = " ".join(random.sample(ACTORS, random.randint(2, 4)))
        director = random.choice(DIRECTORS)
        rating = round(random.uniform(5.0, 9.0), 1)
        year = random.randint(1970, 2025)

        movies.append({
            "id": len(movies) + 1,
            "title": title,
            "overview": overview,
            "genres": "|".join(genres),
            "keywords": "|".join(keywords),
            "cast": cast,
            "director": director,
            "vote_average": rating,
            "release_year": year,
            "poster_path": ""
        })

    # Write to CSV
    fieldnames = ["id", "title", "overview", "genres", "keywords", "cast", "director", "vote_average", "release_year", "poster_path"]
    with open("data/movies.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(movies)

    print(f"Generated {len(movies)} movies -> data/movies.csv")

if __name__ == "__main__":
    generate_movies()
