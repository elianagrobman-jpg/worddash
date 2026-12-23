// All the learning content: the ten topics and 82 words of Monsterish, five worlds with seven stages each.
//   # topic | world | Hebrew title | English title
//   id | word | Hebrew | sentence when the word is new | question | funny sentence for boss chases
const SRC = `
# slime | candy | צְבָעִים | Colors
red | red | אָדֹם | Red! Red slime! | I want red slime! | Oh no! My nose is red!
blue | blue | כָּחֹל | Blue! Blue slime! | I want blue slime! | The blue monster is dancing!
green | green | יָרֹק | Green! Green slime! | I want green slime! | Yuck! My milk is green!
yellow | yellow | צָהֹב | Yellow! Yellow slime! | I want yellow slime! | I have big yellow teeth!
orange | orange | כָּתֹם | Orange! Orange slime! | I want orange slime! | My hair is orange!
purple | purple | סָגֹל | Purple! Purple slime! | I want purple slime! | I see a purple dinosaur!
pink | pink | וָרֹד | Pink! Pink slime! | I want pink slime! | The big bad monster likes pink!
black | black | שָׁחֹר | Black! Black slime! | I want black slime! | It is a black, black night!
# food | candy | אֹכֶל | Food
pizza | pizza | פִּיצָה | Pizza! Yummy pizza! | I want a pizza! | There is a sock on my pizza!
apple | apple | תַּפּוּחַ | Apple! A red apple! | I want an apple! | There is a worm in my apple!
banana | banana | בָּנָנָה | Banana! A yellow banana! | I want a banana! | I put a banana on my head!
egg | egg | בֵּיצָה | An egg! It is an egg! | I want an egg! | Crack! The egg is on my foot!
cake | cake | עוּגָה | Cake! A big cake! | I want a cake! | I am sitting on the cake!
milk | milk | חָלָב | Milk! A glass of milk! | I want some milk! | The spider is swimming in the milk!
cheese | cheese | גְּבִינָה | Cheese! Stinky cheese! | I want some cheese! | This cheese smells like feet!
icecream | ice cream | גְּלִידָה | Ice cream! Cold ice cream! | I want ice cream! | My ice cream is on the cat!
# dark | jungle | חַיּוֹת | Animals
spider | spider | עַכָּבִישׁ | Spider! It is a spider! | Where is the spider? | Help! A spider is in my hair!
bat | bat | עֲטַלֵּף | Bat! It is a bat! | Where is the bat? | The bat sleeps upside down!
cat | cat | חָתוּל | Cat! It is a cat! | Where is the cat? | The cat says: meow!
dog | dog | כֶּלֶב | Dog! It is a dog! | Where is the dog? | The dog ate my shoe!
snake | snake | נָחָשׁ | Snake! It is a snake! | Where is the snake? | The snake says: sss!
frog | frog | צְפַרְדֵּעַ | Frog! It is a frog! | Where is the frog? | Kiss the frog! Mwah!
shark | shark | כָּרִישׁ | Shark! It is a shark! | Where is the shark? | There is a shark in my bath!
dinosaur | dinosaur | דִּינוֹזָאוּר | Dinosaur! It is a dinosaur! | Where is the dinosaur? | The dinosaur has tiny hands!
# ghosts | jungle | מִסְפָּרִים | Numbers
one | one | אַחַת | One! One ghost! | Catch one ghost! | I have one big eye!
two | two | שְׁתַּיִם | Two! Two ghosts! | Catch two ghosts! | Two bats are in the bed!
three | three | שָׁלוֹשׁ | Three! Three ghosts! | Catch three ghosts! | Three frogs are on my head!
four | four | אַרְבַּע | Four! Four ghosts! | Catch four ghosts! | I ate four stinky socks!
five | five | חָמֵשׁ | Five! Five ghosts! | Catch five ghosts! | Give me five!
six | six | שֵׁשׁ | Six! Six ghosts! | Catch six ghosts! | Six sleepy spiders!
seven | seven | שֶׁבַע | Seven! Seven ghosts! | Catch seven ghosts! | I have seven teeth!
eight | eight | שְׁמוֹנֶה | Eight! Eight ghosts! | Catch eight ghosts! | The spider has eight legs!
nine | nine | תֵּשַׁע | Nine! Nine ghosts! | Catch nine ghosts! | Nine silly snakes!
ten | ten | עֶשֶׂר | Ten! Ten ghosts! | Catch ten ghosts! | I ate ten pizzas! Burp!
# arcade | toys | צַעֲצוּעִים | Toys
robot | robot | רוֹבּוֹט | Robot! It is a robot! | Get the robot! | The robot says: beep, beep!
ball | ball | כַּדּוּר | Ball! It is a ball! | Get the ball! | Kick the ball! Goal!
car | car | מְכוֹנִית | Car! A fast car! | Get the car! | The monster drives a car!
rocket | rocket | רָקֶטָה | Rocket! It is a rocket! | Get the rocket! | Three, two, one! Go, rocket!
ninja | ninja | נִינְגָ׳ה | Ninja! It is a ninja! | Get the ninja! | Shh! The ninja is hiding!
unicorn | unicorn | חַד קֶרֶן | Unicorn! It is a unicorn! | Get the unicorn! | The unicorn made a rainbow poo!
dragon | dragon | דְּרָקוֹן | Dragon! It is a dragon! | Get the dragon! | The dragon has hot breath!
crown | crown | כֶּתֶר | Crown! A gold crown! | Get the crown! | I am the king! Where is my crown?
# factory | toys | חֶלְקֵי הַגּוּף | Body
eye | eye | עַיִן | Eye! It is an eye! | Give me an eye! | My eye is as big as a pizza!
nose | nose | אַף | Nose! It is a nose! | Give me a nose! | My nose is green! Achoo!
mouth | mouth | פֶּה | Mouth! It is a mouth! | Give me a big mouth! | Open your mouth and say: aaah!
ear | ear | אֹזֶן | Ear! It is an ear! | Give me an ear! | There is a banana in my ear!
hand | hand | יָד | Hand! It is a hand! | Give me a hand! | A hand is under the bed!
leg | leg | רֶגֶל | Leg! It is a leg! | Give me a leg! | I can jump on one leg!
hair | hair | שֵׂעָר | Hair! Crazy hair! | Give me some hair! | My hair is dancing!
tooth | tooth | שֵׁן | Tooth! It is a tooth! | Give me a tooth! | I have only one tooth!
# haunted | haunt | הַבַּיִת | Home
bed | bed | מִטָּה | Bed! It is a bed! | Where is the bed? | A monster is jumping on my bed!
door | door | דֶּלֶת | Door! It is a door! | Where is the door? | Knock, knock! Open the door!
chair | chair | כִּסֵּא | Chair! It is a chair! | Where is the chair? | The chair is walking!
box | box | קֻפְסָה | Box! It is a box! | Where is the box? | Do not open the box!
window | window | חַלּוֹן | Window! It is a window! | Where is the window? | Who is at the window?
in | in | בְּתוֹךְ | In! The ghost is in the box! | Show me: in the box! | The ghost is in the box!
on | on | עַל | On! The ghost is on the box! | Show me: on the box! | The ghost is on the box!
under | under | מִתַּחַת | Under! The ghost is under the box! | Show me: under the box! | Ouch! The ghost is under the box!
# feelings | haunt | רְגָשׁוֹת | Feelings
happy | happy | שָׂמֵחַ | Happy! I am happy! | Get the happy monster! | Hooray! I am so happy!
sad | sad | עָצוּב | Sad! I am sad! | Get the sad monster! | Boo hoo! I am so sad!
angry | angry | כּוֹעֵס | Angry! I am angry! | Get the angry monster! | Grrr! I am very angry!
scared | scared | מְפֻחָד | Scared! I am scared! | Get the scared monster! | Eek! A mouse! I am scared!
sleepy | sleepy | עָיֵף | Sleepy! I am sleepy! | Get the sleepy monster! | Yawn! I am so sleepy!
hungry | hungry | רָעֵב | Hungry! I am hungry! | Get the hungry monster! | I am hungry! I can eat a house!
silly | silly | מְטֹרְלָל | Silly! I am silly! | Get the silly monster! | Blah blah blah! I am silly!
sick | sick | חוֹלֶה | Sick! I am sick! | Get the sick monster! | Achoo! I am sick!
# disco | space | פְּעֻלּוֹת | Actions
jump | jump | לִקְפֹּץ | Jump! I can jump! | Monster says: jump! | I can jump over the house!
dance | dance | לִרְקֹד | Dance! I can dance! | Monster says: dance! | Dance with the zombie!
sleep | sleep | לִישֹׁן | Sleep! I can sleep! | Monster says: sleep! | Shh! Monsters sleep in the day!
run | run | לָרוּץ | Run! I can run! | Monster says: run! | Run! The dinosaur is coming!
eat | eat | לֶאֱכֹל | Eat! I can eat! | Monster says: eat! | I eat worms for breakfast!
clap | clap | לִמְחֹא כַּפַּיִם | Clap! I can clap! | Monster says: clap! | Clap your hands for the monster!
sing | sing | לָשִׁיר | Sing! I can sing! | Monster says: sing! | I sing in the toilet!
fly | fly | לָעוּף | Fly! I can fly! | Monster says: fly! | Look at me! I can fly!
# party | space | מְדַבְּרִים | Talking
hello | hello | שָׁלוֹם | Hello! Hello, monster! | Say hello! | Hello! I am your new friend!
goodbye | goodbye | לְהִתְרָאוֹת | Goodbye! Goodbye, monster! | Say goodbye! | Goodbye! I am going home!
please | please | בְּבַקָּשָׁה | Please! Ice cream, please! | Say please! | Please, please, please!
thankyou | thank you | תּוֹדָה | Thank you! Thank you, monster! | Say thank you! | A present! Thank you!
yes | yes | כֵּן | Yes! Yes, yes, yes! | Say yes! | Do you like pizza? Yes!
no | no | לֹא | No! No, no, no! | Say no! | Do you eat socks? No!
help | help | הַצִּילוּ | Help! Help me! | Say help! | Help! I am stuck in the slime!
goodnight | good night | לַיְלָה טוֹב | Good night! Good night, monster! | Say good night! | Good night! Sleep tight!
`;
export const PICS = 'red blue green yellow orange purple pink black pizza apple banana egg cake milk cheese icecream spider bat cat dog snake frog shark dinosaur one two three four five six seven eight nine ten eye nose mouth ear hand leg hair tooth happy sad angry scared sleepy hungry silly sick bed door chair box window in on under jump dance sleep run eat clap sing fly robot ball car rocket ninja unicorn dragon crown hello goodbye please thankyou yes no help goodnight'.split(' '); // order in img/pics.webp, ten in a row
export const WORLDS = [
  { id: 'candy', he: 'אֶרֶץ הַמַּמְתַּקִּים', en: 'Candy Land', mon: 'gloop' },
  { id: 'jungle', he: 'הַגּ׳וּנְגֶל הַפָּרוּעַ', en: 'Wild Jungle', mon: 'blink' },
  { id: 'toys', he: 'עִיר הַצַּעֲצוּעִים', en: 'Toy Town', mon: 'drip' },
  { id: 'haunt', he: 'הַבַּיִת הָרָדוּף', en: 'Spooky House', mon: 'creaky' },
  { id: 'space', he: 'מְסִבָּה בֶּחָלָל', en: 'Space Party', mon: 'king' }
].map((w, n) => ({ ...w, n, topics: [], stages: [] }));
export const TOPICS = [], ITEMS = {}, STAGES = [];
{ let t; for (const l of SRC.split('\n')) { if (!l) continue; if (l[0] === '#') { const p = l.slice(2).split(' | '), w = WORLDS.find(x => x.id === p[1]); t = { id: p[0], he: p[2], en: p[3], world: w.n, n: TOPICS.length, w: [] }; TOPICS.push(t); w.topics.push(t); }
    else { const [id, en, he, meet, ask, fun] = l.split(' | '); t.w.push(ITEMS[id] = { id, en, he, meet, ask, fun, topic: t.n, world: t.world, pic: PICS.indexOf(id) }); } } }
for (const w of WORLDS) { const add = s => { s.world = w.n; s.n = w.stages.length; s.i = STAGES.length; s.id = w.id + s.n; w.stages.push(s); STAGES.push(s); };
  for (const t of w.topics) { const h = Math.ceil(t.w.length / 2); add({ kind: 'new', topic: t.n, he: t.he, w: t.w.slice(0, h) }); add({ kind: 'new', topic: t.n, he: t.he, w: t.w.slice(h) }); add({ kind: 'all', topic: t.n, he: t.he, w: t.w }); }
  add({ kind: 'boss', boss: 1, he: 'הַבּוֹס', w: w.topics.flatMap(t => t.w) }); }
