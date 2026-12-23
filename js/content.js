// All the learning content. Edit freely: the format is one item per line.
//   @ id | Hebrew title | English title | what it teaches
//   w word | תרגום | Example with the *word* in stars. | תרגום המשפט
//   g Sentence with the *right* form. / wrong / wrong | הסבר קצר בעברית
//   b chunk|chunk|chunk = תרגום המשפט (sentence to build in order)
const SRC = `
# city | עיר המפלצות | Monster City
@ c1 | מסתובבים בעיר | Around town | מקומות וכיוונים
w bridge | גשר | A monster lives under the *bridge*. | מפלצת גרה מתחת לגשר.
w corner | פינה | The bakery is on the *corner*. | המאפייה נמצאת בפינה.
w library | ספרייה | Please be quiet in the *library*. | נא לשמור על שקט בספרייה.
w bakery | מאפייה | I can smell bread from the *bakery*. | אני מריח לחם מהמאפייה.
w straight | ישר | Go *straight* and then turn left. | לכו ישר ואז פנו שמאלה.
w crowded | צפוף | The train is very *crowded* today. | הרכבת צפופה מאוד היום.
w ticket | כרטיס | You need a *ticket* for the train. | צריך כרטיס לרכבת.
w neighbor | שכן | My *neighbor* is a friendly monster. | השכן שלי הוא מפלצת ידידותית.
g The bank is *next to* the library. / next / near to | "ליד" באנגלית זה next to, עם המילה to.
g The cat is hiding *between* the two cars. / among to / under of | between = בין שני דברים.
g Turn *left* at the corner. / to left of / the left to | אחרי turn אומרים ישר left או right.
b The bus|stops|in front of|the school = האוטובוס עוצר מול בית הספר.
b Go straight|and turn|right|at the bridge = לכו ישר ופנו ימינה בגשר.
@ c2 | כל יום, אותו הדבר | Every day | הווה פשוט: he / she / it + s
w wake up | להתעורר | I *wake up* at seven o'clock. | אני מתעורר בשעה שבע.
w usually | בדרך כלל | She *usually* walks to school. | היא בדרך כלל הולכת ברגל לבית הספר.
w never | אף פעם לא | He *never* brushes his teeth. Yuck! | הוא אף פעם לא מצחצח שיניים. איכס!
w sometimes | לפעמים | We *sometimes* eat pizza for breakfast. | אנחנו לפעמים אוכלים פיצה לארוחת בוקר.
w breakfast | ארוחת בוקר | The monster eats socks for *breakfast*. | המפלצת אוכלת גרביים לארוחת בוקר.
w homework | שיעורי בית | I do my *homework* after lunch. | אני עושה שיעורי בית אחרי ארוחת הצהריים.
w early | מוקדם | Birds wake up very *early*. | ציפורים מתעוררות מוקדם מאוד.
w late | מאוחר, באיחור | Hurry up! We are *late*! | מהרו! אנחנו מאחרים!
g She *goes* to school every day. / go / going | בהווה פשוט, עם he, she, it מוסיפים s או es לפועל.
g My brother *plays* football on Mondays. / play / playing | my brother זה he, לכן מוסיפים s לפועל.
g We *eat* dinner at eight. / eats / eating | עם we, they, I, you הפועל נשאר בלי s.
g The train *leaves* at nine every morning. / leave / leaving | the train זה it, לכן leaves.
b She always|does|her homework|before dinner = היא תמיד עושה שיעורי בית לפני ארוחת הערב.
b My dog|never|wakes up|early = הכלב שלי אף פעם לא מתעורר מוקדם.
@ c3 | מה תהיו כשתהיו גדולים? | Jobs | מקצועות ופעולות
w firefighter | כבאי | A *firefighter* saves people from fires. | כבאי מציל אנשים משריפות.
w scientist | מדען | The *scientist* is looking for a new planet. | המדענית מחפשת כוכב לכת חדש.
w pilot | טייס | The *pilot* flies the plane. | הטייס מטיס את המטוס.
w vet | וטרינר | The *vet* takes care of sick animals. | הווטרינר מטפל בחיות חולות.
w chef | שף, טבח | The *chef* cooks a very strange soup. | השף מבשל מרק מוזר מאוד.
w build | לבנות | They *build* houses for monsters. | הם בונים בתים למפלצות.
w fix | לתקן | Can you *fix* my bike? | אתה יכול לתקן את האופניים שלי?
w dream | חלום | My *dream* is to be a pilot. | החלום שלי הוא להיות טייס.
g He *is* a doctor. / are / be | עם he, she, it משתמשים ב-is.
g My parents *are* teachers. / is / am | הורים זה רבים (they), לכן are.
g I want to be *an* engineer. / a / the an | לפני צליל של תנועה (a, e, i, o, u) אומרים an.
g A chef *cooks* food in a restaurant. / cook / cooking | a chef זה he או she, לכן מוסיפים s.
b I want|to be|a scientist|one day = אני רוצה להיות מדען יום אחד.
b The vet|is helping|a very big|dinosaur = הווטרינרית עוזרת לדינוזאור גדול מאוד.
@ c4 | מה קורה עכשיו? | Right now | הווה מתמשך: am / is / are + ing
w chase | לרדוף אחרי | The monsters *chase* us every day! | המפלצות רודפות אחרינו כל יום!
w climb | לטפס | Cats love to *climb* trees. | חתולים אוהבים לטפס על עצים.
w carry | לסחוב, לשאת | Can you *carry* this heavy bag? | אתה יכול לסחוב את התיק הכבד הזה?
w shout | לצעוק | Please don't *shout* in class. | בבקשה אל תצעקו בכיתה.
w throw | לזרוק | *Throw* the ball to me! | זרקו אליי את הכדור!
w laugh | לצחוק | Funny movies make me *laugh*. | סרטים מצחיקים גורמים לי לצחוק.
w wait | לחכות | *Wait* for me at the station! | חכו לי בתחנה!
w hide | להתחבא | Where can we *hide* from Chompa? | איפה אפשר להתחבא מצ'ומפה?
g Look! The monster *is running*! / runs / run | משהו שקורה ממש עכשיו: is + פועל עם ing.
g I *am eating* lunch right now. / eat / is eating | right now = עכשיו. עם I אומרים am + ing.
g They *are waiting* for the train now. / is waiting / waits | עם they אומרים are + ing.
g Be quiet! The baby *is sleeping*. / sleeps / sleeping | גם is וגם ing. שניהם חייבים להיות.
b The monster|is chasing|us|right now = המפלצת רודפת אחרינו ממש עכשיו.
b We|are hiding|behind|the big tree = אנחנו מתחבאים מאחורי העץ הגדול.
@ c5 | יום של קניות | Shopping day | תיאורים, do / does
w expensive | יקר | This gold robot is too *expensive*. | רובוט הזהב הזה יקר מדי.
w cheap | זול | These socks are very *cheap*. | הגרביים האלה זולים מאוד.
w heavy | כבד | My school bag is so *heavy*! | תיק בית הספר שלי כל כך כבד!
w empty | ריק | Oh no, the cookie jar is *empty*! | אוי לא, צנצנת העוגיות ריקה!
w choose | לבחור | You can *choose* one toy. | אתה יכול לבחור צעצוע אחד.
w pay | לשלם | How much did you *pay* for it? | כמה שילמת על זה?
w enough | מספיק | Do we have *enough* money? | יש לנו מספיק כסף?
w price | מחיר | What is the *price* of this hat? | מה המחיר של הכובע הזה?
g *Do* you like this shirt? / Does / Are | בשאלות עם you, we, they משתמשים ב-do.
g *Does* she have a ticket? / Do / Is | בשאלות עם he, she, it משתמשים ב-does.
g He *doesn't* like vegetables. / don't / isn't | עם he, she, it אומרים doesn't, והפועל בלי s.
g How *much* does it cost? / many / long | שואלים על מחיר: how much.
b Do you|have|enough money|for ice cream = יש לך מספיק כסף לגלידה?
b This hat|is|too expensive|for me = הכובע הזה יקר מדי בשבילי.
@ c6 | בוס: צ'ומפה הרעב | Boss: Chompa | חזרה על כל העיר
g Chompa *eats* everything he sees. / eat / eating | Chompa זה he, לכן eats.
g Run! Chompa *is coming*! / comes / come | זה קורה עכשיו: is + ing.
g Why *does* Chompa eat socks? / do / is | שאלה על he: does.
g We *don't* want to be his lunch! / doesn't / aren't | עם we אומרים don't.
b Chompa|is eating|my homework|again = צ'ומפה שוב אוכל את שיעורי הבית שלי.
b He never|says|thank you|after dinner = הוא אף פעם לא אומר תודה אחרי ארוחת הערב.

# jungle | הג'ונגל האבוד | Lost Jungle
@ j1 | אל תוך הג'ונגל | Into the jungle | מילות טבע
w waterfall | מפל | We can swim under the *waterfall*. | אנחנו יכולים לשחות מתחת למפל.
w path | שביל | Follow the *path* to the temple. | לכו בשביל אל המקדש.
w branch | ענף | A snake is sleeping on the *branch*. | נחש ישן על הענף.
w deep | עמוק | The river is very *deep* here. | הנהר עמוק מאוד כאן.
w treasure | אוצר | The *treasure* is behind the door. | האוצר נמצא מאחורי הדלת.
w island | אי | Nobody lives on this *island*. | אף אחד לא גר על האי הזה.
w wild | פראי | *Wild* animals live in the jungle. | חיות פרא חיות בג'ונגל.
w dangerous | מסוכן | Crocodiles are *dangerous*! | תנינים הם מסוכנים!
g *There is* a monkey in that tree. / There are / They are | דבר אחד: there is. הרבה דברים: there are.
g *There are* many snakes in the jungle. / There is / It is | many snakes זה רבים, לכן there are.
g We walked *through* the forest. / between / on | through = דרך, מצד אחד לצד השני.
b There is|a treasure|behind|the waterfall = יש אוצר מאחורי המפל.
b Follow|the path|to|the old temple = לכו בשביל אל המקדש העתיק.
@ j2 | מה קרה אתמול? | Yesterday | עבר רגיל: ed
w explore | לחקור, לתור | They *explored* the dark cave. | הם חקרו את המערה החשוכה.
w discover | לגלות | We *discovered* a secret door. | גילינו דלת סודית.
w escape | לברוח | The parrot *escaped* from its cage. | התוכי ברח מהכלוב שלו.
w follow | לעקוב אחרי | A monkey *followed* me home. | קוף עקב אחריי הביתה.
w travel | לטייל, לנסוע | They *traveled* by boat last summer. | הם נסעו בסירה בקיץ שעבר.
w arrive | להגיע | We *arrived* at the river at night. | הגענו לנהר בלילה.
w yesterday | אתמול | *Yesterday* I touched a snake. | אתמול נגעתי בנחש.
w ago | לפני (זמן) | I started two hours *ago*. | התחלתי לפני שעתיים.
g Yesterday we *climbed* a tall tree. / climb / climbing | yesterday = אתמול. בעבר מוסיפים ed לפועל.
g Last night the monkeys *danced*. / dances / dancing | last night זה עבר, לכן danced.
g She *stopped* because she was tired. / stoped / stop | פועל קצר שנגמר בעיצור אחד: מכפילים אותו. stop, stopped.
g I *visited* the zoo two days ago. / visit / visits | ago מסמן עבר, לכן visited.
b Yesterday|we discovered|an old map|in a cave = אתמול גילינו מפה ישנה במערה.
b The monkey|followed|us|to the river = הקוף עקב אחרינו אל הנהר.
@ j3 | הפעלים המורדים | Rebel verbs | עבר לא רגיל
w went | הלך, נסע (עבר של go) | We *went* to the jungle by train. | נסענו לג'ונגל ברכבת.
w saw | ראה (עבר של see) | I *saw* a tiger behind the tree. | ראיתי טיגריס מאחורי העץ.
w ate | אכל (עבר של eat) | The monkey *ate* all my bananas. | הקוף אכל את כל הבננות שלי.
w found | מצא (עבר של find) | We *found* gold in the river. | מצאנו זהב בנהר.
w took | לקח (עבר של take) | Someone *took* my shoe! | מישהו לקח לי את הנעל!
w ran | רץ (עבר של run) | They *ran* away from the lion. | הם ברחו מהאריה.
w thought | חשב (עבר של think) | I *thought* it was a log. | חשבתי שזה בול עץ.
w brought | הביא (עבר של bring) | She *brought* a map and water. | היא הביאה מפה ומים.
g Yesterday I *went* to the beach. / goed / go | go הוא פועל לא רגיל. בעבר: went.
g We *saw* three parrots this morning. / seed / see | see הוא פועל לא רגיל. בעבר: saw.
g He *ate* a huge sandwich last night. / eated / eats | eat הוא פועל לא רגיל. בעבר: ate.
g Dad *bought* a new boat last week. / buyed / buys | buy הוא פועל לא רגיל. בעבר: bought.
b I thought|the crocodile|was|a big log = חשבתי שהתנין הוא בול עץ גדול.
b We found|a treasure|and ran|home = מצאנו אוצר ורצנו הביתה.
@ j4 | מי הכי חזק? | Who is the strongest? | השוואות: bigger, the biggest
w faster | מהיר יותר | A cheetah is *faster* than a car. | ברדלס מהיר יותר ממכונית.
w stronger | חזק יותר | Gorillas are *stronger* than people. | גורילות חזקות יותר מאנשים.
w tallest | הגבוה ביותר | The giraffe is the *tallest* animal. | הג'ירפה היא החיה הגבוהה ביותר.
w worse | גרוע יותר | This soup is *worse* than mud. | המרק הזה גרוע יותר מבוץ.
w best | הטוב ביותר | You are the *best* runner here. | אתה הרץ הכי טוב כאן.
w clever | חכם, פיקח | The *clever* monkey opened the box. | הקוף הפיקח פתח את הקופסה.
w brave | אמיץ | You are very *brave*! | אתם מאוד אמיצים!
w huge | ענק | Look at that *huge* spider! | תראו את העכביש הענק הזה!
g An elephant is *bigger* than a mouse. / big / biggest | משווים בין שניים: er + than.
g This is the *biggest* tree in the jungle. / bigger / most big | אחד מתוך כולם: the + est.
g Snakes are *more dangerous* than frogs. / dangerouser / most dangerous | מילה ארוכה: more במקום er.
g My idea is *better* than yours. / gooder / best | good הוא יוצא דופן: good, better, best.
b Gloop|is|bigger than|my house = גלופ גדול יותר מהבית שלי.
b This is|the most dangerous|snake|in the world = זה הנחש המסוכן ביותר בעולם.
@ j5 | מסע הרפתקאות | The adventure | did ו-didn't
w lost | אבוד | Help! We are *lost* in the jungle. | הצילו! הלכנו לאיבוד בג'ונגל.
w map | מפה | The *map* shows a secret path. | המפה מראה שביל סודי.
w rescue | להציל | A brave girl *rescued* the puppy. | ילדה אמיצה הצילה את הגור.
w tent | אוהל | There is a bug in my *tent*! | יש חרק באוהל שלי!
w campfire | מדורה | We told stories around the *campfire*. | סיפרנו סיפורים סביב המדורה.
w suddenly | פתאום | *Suddenly*, a tiger jumped out. | פתאום קפץ החוצה טיגריס.
w finally | סוף סוף | *Finally*, we found the way home. | סוף סוף מצאנו את הדרך הביתה.
w adventure | הרפתקה | Every *adventure* starts with one step. | כל הרפתקה מתחילה בצעד אחד.
g We *didn't see* the snake. / didn't saw / don't saw | אחרי didn't הפועל חוזר לצורת הבסיס: see.
g *Did* you find the treasure yesterday? / Do / Does | שאלה על העבר מתחילה ב-did.
g She *was* scared last night. / were / is | בעבר, עם I, he, she, it אומרים was.
g They *were* in the tent all day. / was / are | בעבר, עם we, you, they אומרים were.
b We didn't|find|the tent|in the dark = לא מצאנו את האוהל בחושך.
b Did you|hear|that strange|noise = שמעתם את הרעש המוזר הזה?
@ j6 | בוס: גלופ הדביק | Boss: Gloop | חזרה על הג'ונגל
g Gloop *fell* into the river yesterday. / falled / falls | fall הוא פועל לא רגיל. בעבר: fell.
g Gloop is *stickier* than honey. / sticky / stickiest | מילה שנגמרת ב-y: מחליפים ל-ier.
g He *didn't* catch us! / wasn't / doesn't | שלילה בעבר: didn't.
g This is the *worst* smell in the world. / worse / baddest | bad הוא יוצא דופן: bad, worse, the worst.
b Gloop|was|the slimiest monster|in the jungle = גלופ היה המפלצת הרירית ביותר בג'ונגל.
b We ran|faster than|the green|monster = רצנו מהר יותר מהמפלצת הירוקה.

# ice | ממלכת הקרח | Frozen Kingdom
@ i1 | איך מזג האוויר? | The weather | מזג אוויר
w storm | סופה | The *storm* is coming. Get inside! | הסופה מגיעה. היכנסו פנימה!
w lightning | ברק | *Lightning* is hotter than the sun. | ברק חם יותר מהשמש.
w freezing | קפוא, קר מאוד | It's *freezing* outside today. | קפוא בחוץ היום.
w cloudy | מעונן | It is *cloudy*, but it isn't raining. | מעונן, אבל לא יורד גשם.
w melt | להינמס | The snowman will *melt* in the sun. | איש השלג יימס בשמש.
w slippery | חלק, מחליק | Be careful, the ice is *slippery*! | זהירות, הקרח חלק!
w forecast | תחזית | The *forecast* says it will snow. | התחזית אומרת שיירד שלג.
w temperature | טמפרטורה | The *temperature* is below zero. | הטמפרטורה מתחת לאפס.
g It *is snowing* right now. / snows / snowing | קורה עכשיו: is + ing.
g It often *rains* in winter. / rain / is raining | דבר שקורה בדרך כלל: הווה פשוט, it rains.
g What's the weather *like* today? / look / how | שואלים: What's the weather like?
b Be careful|because|the ice|is slippery = היזהרו כי הקרח חלק.
b It is|too cold|to swim|today = קר מדי לשחות היום.
@ i2 | מה ללבוש? | What to wear | בגדים
w gloves | כפפות | I lost my *gloves* in the snow. | איבדתי את הכפפות שלי בשלג.
w scarf | צעיף | Her *scarf* is longer than a train. | הצעיף שלה ארוך יותר מרכבת.
w boots | מגפיים | My *boots* are full of water. | המגפיים שלי מלאים במים.
w coat | מעיל | Put on your *coat*, please. | תלבש את המעיל בבקשה.
w sweater | סוודר | Grandma made a *sweater* for the penguin. | סבתא סרגה סוודר לפינגווין.
w pocket | כיס | There is a snowball in my *pocket*. | יש כדור שלג בכיס שלי.
w comfortable | נוח | These boots are very *comfortable*. | המגפיים האלה מאוד נוחים.
w take off | להוריד (בגד) | *Take off* your wet socks. | תורידו את הגרביים הרטובים.
g *These* gloves are mine. / This / That | הרבה דברים קרובים: these. דבר אחד: this.
g Where are my *gloves*? They were here! / glove / a glove | are ו-they מראים שמדובר ברבים.
g He is *wearing* a funny hat. / wear / wears | is + ing: מה הוא לובש עכשיו.
g *That* penguin over there is cute. / Those / These | דבר אחד רחוק: that. הרבה רחוקים: those.
b Put on|your warm coat|before|you go outside = לבשו את המעיל החם לפני שאתם יוצאים.
b She is wearing|a red scarf|and|black boots = היא לובשת צעיף אדום ומגפיים שחורים.
@ i3 | מה יהיה מחר? | Tomorrow | עתיד: will, going to
w tomorrow | מחר | *Tomorrow* we will build an igloo. | מחר נבנה איגלו.
w soon | בקרוב | The snow will stop *soon*. | השלג ייפסק בקרוב.
w plan | תוכנית | Do you have a *plan*? | יש לכם תוכנית?
w invite | להזמין | I will *invite* all the penguins. | אני אזמין את כל הפינגווינים.
w promise | להבטיח | I *promise* I will be careful. | אני מבטיח שאהיה זהיר.
w future | עתיד | In the *future*, cars will fly. | בעתיד, מכוניות יעופו.
w maybe | אולי | *Maybe* it will snow tonight. | אולי יירד שלג הלילה.
w probably | כנראה | He will *probably* be late. | הוא כנראה יאחר.
g Tomorrow we *will build* a snowman. / built / builds | tomorrow = מחר. עתיד: will + פועל בסיס.
g She is *going to* visit us next week. / go to / goes to | תוכנית לעתיד: is going to + פועל.
g I think it *will* snow tonight. / is / does | תחזית או ניחוש על העתיד: will.
g They *won't* come tomorrow. / don't will / didn't | won't הוא הקיצור של will not.
b Tomorrow|we are going to|build|an ice castle = מחר אנחנו הולכים לבנות טירת קרח.
b I promise|I will|bring|the hot chocolate = אני מבטיח שאביא את השוקו החם.
@ i4 | אאוץ'! כואב לי | Ouch! | בריאות, should ו-must
w headache | כאב ראש | Loud music gives me a *headache*. | מוזיקה חזקה עושה לי כאב ראש.
w fever | חום (מחלה) | She has a *fever*, so she is in bed. | יש לה חום, אז היא במיטה.
w medicine | תרופה | This *medicine* tastes like fish. | לתרופה הזאת יש טעם של דג.
w hurt | לכאוב | My feet *hurt* after the race. | הרגליים שלי כואבות אחרי המרוץ.
w healthy | בריא | Fruit is *healthy* and yummy. | פירות הם בריאים וטעימים.
w rest | לנוח | You need to *rest* today. | אתה צריך לנוח היום.
w knee | ברך | I fell and hurt my *knee*. | נפלתי וקיבלתי מכה בברך.
w shoulder | כתף | A penguin is sitting on my *shoulder*. | פינגווין יושב לי על הכתף.
g You *should* drink a lot of water. / should to / are should | should = כדאי. אחריו פועל בסיס, בלי to.
g He *must* wear a helmet. / musts / must to | must = חייב. לא מוסיפים s ולא to.
g You *shouldn't* eat yellow snow! / don't should / not should | shouldn't = לא כדאי.
g She *has* a cold. / have / is | להיות מצונן: have a cold. עם she: has.
b You should|wear|a warm hat|in the snow = כדאי לך לחבוש כובע חם בשלג.
b My knee|hurts|because|I fell down = הברך שלי כואבת כי נפלתי.
@ i5 | מתי זה קורה? | When? | in / on / at, חודשים וזמן
w midnight | חצות | The party ends at *midnight*. | המסיבה נגמרת בחצות.
w weekend | סוף שבוע | What are you doing this *weekend*? | מה אתם עושים בסוף השבוע?
w month | חודש | December is a cold *month*. | דצמבר הוא חודש קר.
w during | במשך, בזמן | He fell asleep *during* the movie. | הוא נרדם בזמן הסרט.
w until | עד | Wait here *until* I come back. | חכו כאן עד שאחזור.
w season | עונה | Winter is my favorite *season*. | החורף הוא העונה האהובה עליי.
w birthday | יום הולדת | The penguin's *birthday* is in January. | יום ההולדת של הפינגווין בינואר.
w quarter | רבע | It is a *quarter* past ten. | השעה עשר ורבע.
g My birthday is *in* May. / on / at | לפני חודש, שנה או עונה: in.
g We have English *on* Sunday. / in / at | לפני יום בשבוע: on.
g School starts *at* eight o'clock. / in / on | לפני שעה: at.
g The owl wakes up *at* night. / in / on | יוצא דופן: at night. אבל in the morning.
b My birthday|is|on|the first of March = יום ההולדת שלי הוא באחד במרץ.
b Wait|here|until|the storm stops = חכו כאן עד שהסופה תיפסק.
@ i6 | בוס: פלאפי הפרוותי | Boss: Fluffy | חזרה על ממלכת הקרח
g Fluffy *will* never catch me! / is / does | עתיד: will.
g You *should* run now! / should to / shoulds | אחרי should בא פועל בסיס.
g Fluffy was born *in* winter. / on / at | לפני עונה: in.
g *Those* mountains are very far. / That / This | הרבה דברים רחוקים: those.
b Fluffy|is going to|hug you|until midnight = פלאפי הולך לחבק אותך עד חצות.
b If you|are cold|hug|a fluffy monster = אם קר לך, חבק מפלצת פרוותית.

# haunt | עיר הרפאים | Ghost Town
@ h1 | רגשות של רוחות | Ghostly feelings | רגשות ותכונות
w nervous | לחוץ, עצבני | Ghosts make me *nervous*. | רוחות עושות אותי לחוץ.
w proud | גאה | I am so *proud* of you! | אני כל כך גאה בכם!
w bored | משועמם | The vampire is *bored* in his castle. | הערפד משועמם בטירה שלו.
w surprised | מופתע | She was *surprised* to see a ghost. | היא הופתעה לראות רוח רפאים.
w lonely | בודד | The *lonely* ghost wants a friend. | הרוח הבודדה רוצה חבר.
w jealous | מקנא | He is *jealous* of my new broom. | הוא מקנא במטאטא החדש שלי.
w polite | מנומס | Even monsters can be *polite*. | אפילו מפלצות יכולות להיות מנומסות.
w lazy | עצלן | The *lazy* zombie sleeps all day. | הזומבי העצלן ישן כל היום.
g This movie is *boring*. / bored / bore | ing מתאר את הדבר. ed מתאר איך אנחנו מרגישים.
g I am *bored*. Let's play! / boring / bore | איך אני מרגיש: bored, עם ed.
g She is afraid *of* spiders. / from / with | פוחדים ממשהו: afraid of, ולא from.
g He is good *at* chess. / in / with | טוב במשהו: good at.
b The lonely|ghost|is looking for|a friend = הרוח הבודדה מחפשת חבר.
b I was|so surprised|that|I screamed = הייתי כל כך מופתע שצרחתי.
@ h2 | עולם הפוך | Opposites | הפכים
w ancient | עתיק | An *ancient* curse protects the castle. | קללה עתיקה מגינה על הטירה.
w noisy | רועש | The ghosts upstairs are *noisy*. | הרוחות למעלה רועשות.
w wide | רחב | The door is not *wide* enough. | הדלת לא מספיק רחבה.
w narrow | צר | We ran down a *narrow* street. | רצנו ברחוב צר.
w asleep | ישן | Shh! The dragon is *asleep*. | ששש! הדרקון ישן.
w awake | ער | I stayed *awake* all night. | נשארתי ער כל הלילה.
w appear | להופיע | Ghosts *appear* at midnight. | רוחות מופיעות בחצות.
w disappear | להיעלם | My cookies always *disappear*! | העוגיות שלי תמיד נעלמות!
g It is not possible. It is *impossible*! / unpossible / dispossible | im היא קידומת שהופכת את המשמעות של possible.
g This chair is very *uncomfortable*. / discomfortable / incomfortable | un הופכת את המשמעות: לא נוח.
g He is *unhappy* because he lost. / dishappy / nothappy | un + happy = לא שמח.
b The castle|is ancient|but|the wifi is new = הטירה עתיקה, אבל הוויי-פיי חדש.
b The ghost|appeared|and then|disappeared = הרוח הופיעה ואז נעלמה.
@ h3 | בלש הרוחות | Ghost detective | מילות שאלה
w clue | רמז | The detective found a *clue*. | הבלשית מצאה רמז.
w solve | לפתור | Can you *solve* the mystery? | אתם יכולים לפתור את התעלומה?
w secret | סוד | Can you keep a *secret*? | אתה יכול לשמור סוד?
w whisper | ללחוש | Why do you always *whisper*? | למה אתה תמיד לוחש?
w true | נכון, אמיתי | Is the story really *true*? | הסיפור באמת אמיתי?
w guess | לנחש | *Guess* who is behind the door! | נחשו מי מאחורי הדלת!
w strange | מוזר | I heard a *strange* noise. | שמעתי רעש מוזר.
w thief | גנב | The *thief* left a muddy footprint. | הגנב השאיר טביעת רגל בוצית.
g *Whose* hat is this? / Who / Who's | whose = של מי.
g *How often* do you see ghosts? Every night! / How long / How many | התשובה היא תדירות, לכן how often.
g *Which* door is the right one, this or that? / Who / Where | בוחרים מתוך אפשרויות: which.
g *Why* are you hiding? Because I'm scared! / When / Who | התשובה מתחילה ב-because, לכן why.
b Who|is hiding|behind|the red curtain = מי מתחבא מאחורי הווילון האדום?
b What time|does|the ghost|wake up = באיזו שעה הרוח מתעוררת?
@ h4 | של מי זה? | Whose is it? | כינויים ושייכות
w borrow | לשאול (לקחת בהשאלה) | Can I *borrow* your broom? | אפשר לשאול את המטאטא שלך?
w lend | להשאיל | I can *lend* you my flashlight. | אני יכול להשאיל לך את הפנס שלי.
w belong | להיות שייך | This crown doesn't *belong* to you. | הכתר הזה לא שייך לך.
w share | לחלוק | Friends *share* their candy. | חברים חולקים את הממתקים שלהם.
w own | משלו | Every ghost has its *own* room. | לכל רוח יש חדר משלה.
w each other | זה את זה | The twins scare *each other*. | התאומים מפחידים זה את זה.
w steal | לגנוב | Don't *steal* my pumpkin! | אל תגנוב לי את הדלעת!
w return | להחזיר, לחזור | Please *return* the book on Monday. | בבקשה להחזיר את הספר ביום שני.
g This broom is *mine*. / my / me | my בא לפני שם עצם. mine עומד לבד.
g Give the candy to *them*. / they / their | אחרי פועל או מילת יחס: them.
g The dog is wagging *its* tail. / it's / it | its = שלו. it's הוא קיצור של it is.
g *Their* house is haunted. / They're / There | their = שלהם. they're זה they are, there זה שם.
b Can I|borrow|your|magic hat = אפשר לשאול את כובע הקסם שלך?
b That pumpkin|is mine|and this one|is yours = הדלעת ההיא שלי, והדלעת הזאת שלך.
@ h5 | פעלים עם זנב | Phrasal verbs | פעלים מורכבים
w give up | לוותר | Never *give up*! You can do it! | לעולם אל תוותרו! אתם יכולים!
w turn off | לכבות | Don't *turn off* the light! | אל תכבו את האור!
w turn on | להדליק | *Turn on* the flashlight, quickly! | הדליקו את הפנס, מהר!
w look for | לחפש | I'm going to *look for* my cat. | אני הולך לחפש את החתול שלי.
w look after | לטפל ב, לשמור על | Who will *look after* the baby dragon? | מי ישמור על גור הדרקונים?
w find out | לגלות (מידע) | Let's *find out* who did it. | בואו נגלה מי עשה את זה.
w get up | לקום | Vampires *get up* at sunset. | ערפדים קמים בשקיעה.
w run away | לברוח | Don't *run away*, I'm friendly! | אל תברחו, אני ידידותי!
g I can't find my keys. I'm looking *for* them. / after / at | look for = לחפש. look after = לטפל.
g It's dark. Please turn *on* the light. / off / up | turn on = להדליק. turn off = לכבות.
g Grandma looks *after* us when Mom works. / for / at | look after = לשמור על, לטפל ב.
b Don't|give up|before|you try = אל תוותרו לפני שאתם מנסים.
b Turn off|the TV|and|go to sleep = כבו את הטלוויזיה ולכו לישון.
@ h6 | בוס: קריקי מתחת למיטה | Boss: Creaky | חזרה על עיר הרפאים
g Creaky is afraid *of* the light. / from / with | afraid of, ולא from.
g *Whose* bed is he hiding under? / Who / Who's | whose = של מי.
g The purple bed is *his*. / he / him | his = שלו, גם כשהמילה עומדת לבד.
g Creaky's jokes are really *boring*. / bored / bore | תיאור של הדבר עצמו: boring.
b Creaky|never|gives up|at night = קריקי אף פעם לא מוותר בלילה.
b Let's|find out|who is hiding|under the bed = בואו נגלה מי מתחבא מתחת למיטה.

# space | תחנת החלל | Space Station
@ s1 | ממריאים! | Lift off! | מילות חלל
w planet | כוכב לכת | Jupiter is the biggest *planet*. | צדק הוא כוכב הלכת הגדול ביותר.
w astronaut | אסטרונאוט | The *astronaut* is floating in space. | האסטרונאוטית מרחפת בחלל.
w gravity | כוח המשיכה | There is less *gravity* on the moon. | על הירח יש פחות כוח משיכה.
w launch | לשגר | They will *launch* the rocket at noon. | ישגרו את הרקטה בצהריים.
w land | לנחות | The spaceship will *land* on Mars. | החללית תנחת על מאדים.
w universe | יקום | The *universe* is bigger than we think. | היקום גדול יותר ממה שאנחנו חושבים.
w distance | מרחק | The *distance* to the sun is huge. | המרחק לשמש עצום.
w alien | חייזר | The *alien* speaks perfect English. | החייזר מדבר אנגלית מושלמת.
g The Earth *moves* around the sun. / move / is move | עובדה שתמיד נכונה: הווה פשוט, it moves.
g *The* moon is full tonight. / A / An | יש רק ירח אחד שלנו, לכן the.
g Mars is *farther* than the moon. / far / farthest | far הוא יוצא דופן: far, farther, the farthest.
b The rocket|will land|on|a small planet = הרקטה תנחת על כוכב לכת קטן.
b Astronauts|sleep|in|special bags = אסטרונאוטים ישנים בשקים מיוחדים.
@ s2 | גאדג'טים | Gadgets | טכנולוגיה
w screen | מסך | Don't touch the *screen* with jam! | אל תיגעו במסך עם ריבה!
w battery | סוללה | My robot's *battery* is empty. | הסוללה של הרובוט שלי ריקה.
w button | כפתור | Never press the red *button*. | לעולם אל תלחצו על הכפתור האדום.
w invent | להמציא | She wants to *invent* a flying bike. | היא רוצה להמציא אופניים מעופפים.
w message | הודעה | I got a *message* from an alien. | קיבלתי הודעה מחייזר.
w search | לחפש | *Search* for the answer online. | חפשו את התשובה ברשת.
w machine | מכונה | This *machine* makes ice cream. | המכונה הזאת מכינה גלידה.
w useful | שימושי | A robot is more *useful* than a rock. | רובוט שימושי יותר מאבן.
g You *can* talk to this robot. / can to / cans | אחרי can בא פועל בסיס, בלי to ובלי s.
g I use my tablet *to learn* English. / for learn / learning to | מטרה, "כדי ל": to + פועל בסיס.
g *Don't press* the red button! / Not press / No pressing the | הוראה שלילית: don't + פועל בסיס.
b This machine|turns|old socks|into pizza = המכונה הזאת הופכת גרביים ישנים לפיצה.
b I forgot|to charge|the robot's|battery = שכחתי להטעין את הסוללה של הרובוט.
@ s3 | כמה יש? | How many? | some, any, much, many
w a few | כמה, מעט (נספר) | I have *a few* questions. | יש לי כמה שאלות.
w plenty | המון, בשפע | We have *plenty* of time. | יש לנו המון זמן.
w nothing | שום דבר | There is *nothing* in the box. | אין שום דבר בקופסה.
w everyone | כולם | *Everyone* is ready for the launch. | כולם מוכנים לשיגור.
w somewhere | איפשהו | My helmet is *somewhere* here. | הקסדה שלי נמצאת איפשהו כאן.
w half | חצי | An alien ate *half* of my sandwich. | חייזר אכל חצי מהכריך שלי.
w amount | כמות | That is a large *amount* of slime. | זאת כמות גדולה של סליים.
w both | שניהם | *Both* robots are broken. | שני הרובוטים מקולקלים.
g How *many* stars can you see? / much / a lot | כוכבים אפשר לספור: how many.
g We don't have *much* water left. / many / a few | מים אי אפשר לספור: much.
g Is there *any* food in the ship? / many / a | בשאלות ובשלילה: any.
g There is *some* juice in the cup. / any / many | במשפט חיובי: some.
b How many|moons|does|Mars have = כמה ירחים יש למאדים?
b There isn't|any oxygen|on|the moon = אין חמצן על הירח.
@ s4 | כבר עשיתי את זה! | I've done it! | have / has + V3
w already | כבר | I have *already* finished. | כבר סיימתי.
w yet | עדיין (בשלילה ושאלה) | We haven't landed *yet*. | עדיין לא נחתנו.
w ever | אי פעם | Have you *ever* met an alien? | פגשת אי פעם חייזר?
w since | מאז | I have lived here *since* 2020. | אני גר כאן מאז 2020.
w experience | חוויה, ניסיון | Flying was an amazing *experience*. | הטיסה הייתה חוויה מדהימה.
w journey | מסע | The *journey* to Mars takes months. | המסע למאדים אורך חודשים.
w trip | טיול | Our *trip* to the moon was great. | הטיול שלנו לירח היה נהדר.
w impossible | בלתי אפשרי | Nothing is *impossible* in space. | שום דבר לא בלתי אפשרי בחלל.
g I have *seen* that movie before. / saw / see | אחרי have באה הצורה השלישית: see, saw, seen.
g She *has* never been to the moon. / have / is | עם he, she, it אומרים has.
g Have you ever *eaten* space food? / ate / eat | אחרי have: eat, ate, eaten.
g They have lived here *for* two years. / since / from | for = משך זמן. since = נקודת התחלה.
b I have never|seen|such a big|spaceship = מעולם לא ראיתי חללית כל כך גדולה.
b The robot|has already|eaten|my homework = הרובוט כבר אכל את שיעורי הבית שלי.
@ s5 | אם, כי, אבל | If, because, but | מילות קישור ותנאי
w because | כי, בגלל ש | I'm smiling *because* we won. | אני מחייך כי ניצחנו.
w although | למרות ש | We played *although* it was late. | שיחקנו למרות שהיה מאוחר.
w unless | אלא אם כן | Don't call *unless* it's important. | אל תתקשרו אלא אם כן זה חשוב.
w instead | במקום זאת | No soda? I'll have water *instead*. | אין סודה? אשתה מים במקום.
w while | בזמן ש | Hold on *while* I press the button. | החזיקו חזק בזמן שאני לוחץ על הכפתור.
w reason | סיבה | Is there a *reason* for this noise? | יש סיבה לרעש הזה?
w agree | להסכים | I *agree* with the robot. | אני מסכים עם הרובוט.
w decide | להחליט | We need to *decide* now. | אנחנו צריכים להחליט עכשיו.
g I was tired, *so* I went to bed. / because / or | so = לכן, מה קרה בעקבות זה.
g I went to bed *because* I was tired. / so / but | because = כי, מה הסיבה.
g If it *rains*, we will stay inside. / will rain / rained | אחרי if בא הווה, ובחלק השני will.
g He is small *but* very strong. / so / because | but = אבל, ניגוד.
b If you|press this button|the ship|will explode = אם תלחצו על הכפתור הזה, החללית תתפוצץ.
b We stayed|although|the alien|was angry = נשארנו למרות שהחייזר כעס.
@ s6 | בוס: המלך סטינקי | Boss: King Stinky | המבחן הגדול
g The king has *never* washed his socks. / ever / yet | has never = מעולם לא.
g If he *catches* us, we will smell bad! / will catch / caught | אחרי if בא הווה: catches.
g His feet smell *worse* than old cheese. / bad / worst | bad, worse, the worst.
g He *went* to the shower in 2010. / has gone / goed | זמן מסוים בעבר: עבר פשוט, went.
g There aren't *any* clean socks here. / some / no | שלילה: any.
b The king|is chasing us|because|we took his crown = המלך רודף אחרינו כי לקחנו לו את הכתר.
b If you|never give up|you will|win = אם לעולם לא תוותרו, תנצחו.
`;
export const WORLDS = [], STAGES = [], ITEMS = {};
const strip = s => s.replace(/\*/g, '');
{ let W, S;
  for (const raw of SRC.split('\n')) {
    const l = raw.trim(); if (!l) continue; const t = l[0], r = l.slice(1).trim(), p = r.split(/\s*\|\s*/);
    if (t === '#') WORLDS.push(W = { id: p[0], he: p[1], en: p[2], n: WORLDS.length, stages: [] });
    else if (t === '@') { S = { id: p[0], he: p[1], en: p[2], focus: p[3], world: W.n, n: W.stages.length, i: STAGES.length, w: [], g: [], b: [] }; S.boss = S.n === 5; W.stages.push(S); STAGES.push(S); }
    else { let it;
      if (t === 'w') it = { k: 'w', en: p[0], he: p[1], s: p[2], sh: p[3], say: p[0], full: strip(p[2]) };
      else if (t === 'g') { const [a, ...o] = p[0].split(' / '); const m = [...a.matchAll(/\*(.+?)\*/g)].map(x => x[1]); it = { k: 'g', s: a, ok: m[0], no: o, tip: p[1], full: strip(a) }; }
      else { const [a, h] = r.split(' = '), c = a.split('|').map(x => x.trim()), q = /\?$/.test(h); it = { k: 'b', c, he: h, full: c.join(' ') + (q ? '?' : '.') }; }
      it.id = S.id + t + S[t].length; it.st = S.i; S[t].push(it); ITEMS[it.id] = it; } } }
