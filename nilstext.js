// «Стоянка два дня» / "A Two-Day Stop": the words of the second story in two languages, side by side, so that neither is a translation done afterwards.
// All the people are invented; the sights, the metro and what is told about the buildings are real.
// The engine of the story: two backpacks were swapped on the train. Belyaev goes by the timetable from Nils's notebook and is always on time; Nils has lost his timetable and is always late. Every fact below serves that.
// A line: [who, Russian, English, { s the shot (cine.js), o its numbers, g the gesture of the speaker, G the gesture of the listener }]. {q, o}: a choice, every answer is right. {w}: a pause. {f}: something is done (nils.js).
// Nils speaks no Russian: everything that is said to him is said in English, by most people in simple English. { r: 1 }: people speak Russian among themselves. The voices follow this in both versions of the game; the Russian text of an English line is its subtitle.
// Rules for the lines: people say what they need to say; one joke a scene at most, and it comes from the situation; nobody explains the moral.
export const WHO = {
  N: ['Нильс', 'Nils'], G: ['Галина, проводница', 'Galina, train conductor'], T: ['Антонина Павловна', 'Antonina Pavlovna'], K: ['Костя', 'Kostya'], U: ['Билетёр', 'Usher'], X: ['Олег', 'Oleg'], Z: ['Смотритель', 'Zookeeper'], B: ['Виктор Степанович', 'Viktor Stepanovich'],
  I: ['Лидия Сергеевна', 'Lidiya Sergeyevna'], J: ['Борис', 'Boris'], Y: ['Продавщица варежек', 'Mitten seller'], P: ['Прохожий', 'Passer-by'], O: ['Сосед', 'Neighbour'], C: ['Проводница', 'Conductor'], V: ['Объявление', 'Announcement'],
};
export const SAY = {
  // ------------------------------------------------------------ 12 January
  train: [['V', 'Скорый поезд Москва — Владивосток прибыл на первый путь. Стоянка один час.', 'The express train from Moscow to Vladivostok has arrived at platform one. It stops for one hour.', { r: 1 }]],
  galina: [
    ['N', 'Галина, подождите! Это не мой рюкзак.', 'Galina, wait! This is not my backpack.', { s: 'two' }],
    ['G', 'Как не ваш? Синий. Коврик жёлтый. Ваш!', 'How not your? Blue. Mat is yellow. Your!', { s: 'a' }],
    ['N', 'Мой точно такой же. Но внутри чужие вещи.', 'Mine looks exactly the same. But the things inside are not mine.', { s: 'm' }],
    ['G', 'Значит, ошибка. С вами в купе ехал мужчина. Беляев, Виктор Степанович. Вышел первым, десять минут назад.', 'Then is mistake. In kupe with you was man. Belyaev, Viktor Stepanovich. He go first. Ten minutes ago.', { s: 'a' }],
    ['N', 'У меня там паспорт. И билет до Владивостока.', 'My passport is in there. And my ticket to Vladivostok.', { s: 'm' }],
    ['G', 'Господи, как же это по-английски…', 'Oh my, how do you say it in English…', { s: 'a', r: 1 }],
    ['G', 'Ваш поезд послезавтра. Восемнадцать двадцать, та же платформа. Без паспорта не поедете. Мне жаль.', 'Your train is after tomorrow. Eighteen twenty, same platform. Without passport you not go. I am sorry.', { s: 'a' }],
    ['N', 'А телефон его у вас есть? Или адрес?', 'Do you have his phone number? Or an address?', { s: 'm' }],
    ['G', 'Нет, нам не дают. Посмотрите в рюкзаке. Может, поймёте, где искать.', 'No, they not give us. You look in backpack. Maybe you understand where to find.', { s: 'a', g: 'point' }],
  ],
  film0: [
    ['N', 'Здравствуйте, это «Следующая станция». Меня зовут Нильс Экберг, я еду поездами из Мальмё во Владивосток.', 'Hello, this is Next Stop. My name is Nils Ekberg, and I am travelling by train from Malmö to Vladivostok.'],
    ['N', 'В Новосибирске у меня два дня. Я хотел снять оперу, ледовый городок, зоопарк и метромост.', 'I have two days in Novosibirsk. I was going to film the opera, the ice town, the zoo and the metro bridge.'],
    ['N', 'Теперь мне ещё нужно найти человека, который уехал с моим рюкзаком. В рюкзаке мой паспорт.', 'Now I also have to find the man who left with my backpack. My passport is in it.'],
  ],
  tonya: [
    ['T', 'Нильс? Проходите, проходите. Я Антонина Павловна. Комната готова, чай горячий.', 'Nils? Come in, come in. I am Antonina Pavlovna. The room is ready, the tea is hot.'],
    ['N', 'Здравствуйте. У меня неприятность. В поезде перепутали рюкзаки, и мой паспорт уехал с соседом.', 'Good afternoon. I am in trouble. Two backpacks were swapped on the train, and my passport has gone off with another passenger.'],
    ['K', 'Я Костя, внук. Смотрю ваш канал. Давайте помогу искать.', 'I am Kostya, her grandson. I watch your channel. Let me help you look.'],
    ['N', 'У него билет в оперу на сегодня, на восемнадцать тридцать. Только билет теперь у меня.', 'He has a ticket for the opera tonight, at half past six. Only now I have the ticket.'],
    ['K', 'А что в вашем рюкзаке? Он ведь тоже его откроет.', 'And what is in your backpack? He will open it too.'],
    ['N', 'Одежда, паспорт и блокнот. В блокноте весь мой план по часам. В восемнадцать ноль-ноль как раз опера.', 'Clothes, my passport and a notebook. The notebook has my whole plan, hour by hour. At six o\'clock it says: the opera.'],
    ['K', 'Тогда он знает, где вас ждать. Театр рядом, пойдёмте.', 'Then he knows where to wait for you. The theatre is close, let us go.'],
    ['T', 'В этой куртке вы дойдёте до угла, не дальше.', 'In this jacket you will go to the corner, not more.'],
    ['T', 'Костя, как по-английски «тулуп»?', 'Kostya, how do you say “tulup” in English?', { r: 1 }],
    ['K', 'Sheepskin coat.', 'Sheepskin coat.'],
    ['T', 'Sheepskin coat. Это моего мужа. Берите, и шапку тоже.', 'Sheepskin coat. It was my husband\'s. Take it, and the hat too.'],
    { f: 'coat' },
    ['N', 'Спасибо. Я верну.', 'Thank you. I will bring it back.'],
  ],
  film1: [
    ['N', 'Новосибирский оперный театр. Купол шестьдесят метров шириной, и внутри ни одной опоры.', 'The Novosibirsk opera house. The dome is sixty metres wide, and there is not a single column inside.'],
    ['N', 'Он открылся двенадцатого мая сорок пятого года, через три дня после конца войны.', 'It opened on the twelfth of May 1945, three days after the end of the war.'],
  ],
  usher: [
    ['U', 'Простите, вы Нильс Экберг?', 'Excuse me, are you Nils Ekberg?', { s: 'two' }],
    ['N', 'Да. Откуда вы знаете?', 'Yes. How do you know?', { s: 'm' }],
    ['U', 'Вас искал мужчина с таким же рюкзаком. Ждал с шести часов, у всех высоких спрашивал, не швед ли.', 'A man was looking for you, with the same backpack. He waited from six o\'clock. He asked all the tall men if they are Swedish.', { s: 'a' }],
    ['N', 'А где он сейчас?', 'Where is he now?', { s: 'm' }],
    ['U', 'Минут пятнадцать как уехал. Я предлагала провести его без билета, а он торопился. Оставил вам записку.', 'He left fifteen minutes ago. I said, come in without a ticket, but he was in a hurry. He left you a note.', { s: 'a', g: 'point' }],
  ],
  note1: [
    ['N', 'Он идёт по моему плану. Точно по часам.', 'He is following my plan. To the minute.', { s: 'm' }],
    ['K', 'А мы опоздали на сорок минут. До набережной две остановки на метро, успеем к восьми.', 'And we are forty minutes late. The embankment is two stops away by metro, we can be there by eight.', { s: 'a' }],
  ],
  metro: [
    ['K', 'Линий всего две, пересадка одна: «Красный проспект» и «Сибирская». Запомните, это быстрее любого такси.', 'There are only two lines and one change: Krasny Prospekt and Sibirskaya. Remember it, it is faster than any taxi.'],
    ['K', 'Нам в сторону «Площади Маркса», выходим на «Речном вокзале».', 'We need the train to Ploshchad Marksa, and we get off at Rechnoy Vokzal.'],
  ],
  film3: [
    ['N', 'Ледовый городок на берегу Оби. Его строят к Новому году, а весной он просто растает.', 'The ice town on the bank of the Ob. They build it for the New Year, and in spring it simply melts.'],
    ['N', 'Днём лёд прозрачный. Вечером его подсвечивают изнутри.', 'By day the ice is clear. In the evening they light it from inside.'],
  ],
  spot: [
    ['K', 'Нильс, смотрите! На большой горке, синий рюкзак.', 'Nils, look! On the big slide, a blue backpack.', { s: 'a', g: 'point' }],
    ['N', 'Виктор Степанович! Не слышит. Сейчас съедет.', 'Viktor Stepanovich! He can\'t hear me. He is about to go down.', { s: 'top' }],
    ['K', 'Через горку будет быстрее всего. Только держитесь на ногах, там чистый лёд.', 'The slide is the fastest way. But stay on your feet, it is bare ice.', { s: 'a' }],
  ],
  oleg: [
    ['N', 'Извините… Вы Виктор Степанович?', 'Excuse me… Are you Viktor Stepanovich?', { s: 'two' }],
    ['X', 'Нет, я Олег. Вы не ушиблись?', 'No, I am Oleg. Are you okay?', { s: 'a' }],
    ['N', 'Кажется, нет. Простите. У вас рюкзак похожий.', 'I don\'t think so. I am sorry. Your backpack looks like mine.', { s: 'm' }],
    ['X', 'А, так вы швед! Меня просили вас найти. Пожилой мужчина стоял у входа, замёрз и уехал. Вот, это вам.', 'Ah, you are the Swede! I was asked to find you. An old man was standing at the entrance, he got cold and went home. Here, this is for you.', { s: 'a', g: 'point' }],
  ],
  note2: [
    ['K', 'Я снял, как вы съехали. Давайте выложу в городскую группу и напишу, что вы ищете Беляева.', 'I filmed you coming down. Let me post it in the city group and write that you are looking for Belyaev.', { s: 'a' }],
    ['N', 'Обязательно с падением?', 'Does the fall have to be in it?', { s: 'm' }],
    ['K', 'Без падения никто не досмотрит.', 'Without the fall nobody will watch to the end.', { s: 'a' }],
    ['N', 'Хорошо. Выкладывайте.', 'All right. Post it.', { s: 'm' }],
  ],
  // ------------------------------------------------------------ 13 January
  morning2: [
    ['K', 'Две тысячи человек поделились роликом. Теперь вас будут узнавать.', 'Two thousand people have shared the video. People will recognise you now.', { s: 'two' }],
    ['N', 'А Беляев не написал?', 'And no word from Belyaev?', { s: 'm' }],
    ['K', 'Нет. Пишут только, что он живёт на левом берегу и каждый день ходит на лыжах. Ему семьдесят пять.', 'No. They only say that he lives on the left bank and goes skiing every day. He is seventy-five.', { s: 'a' }],
    ['N', 'В тринадцать ноль-ноль зоопарк, белые медведи. На этот раз я буду вовремя.', 'At one o\'clock it is the zoo, the polar bears. This time I will be on time.', { s: 'm' }],
    ['K', 'Езжайте, у меня сегодня экзамен. Вечером расскажете.', 'Go on, I have an exam today. Tell me about it tonight.', { s: 'two', g: 'wave' }],
  ],
  film4: [
    ['N', 'Белые медведи Новосибирского зоопарка. Здесь у них регулярно рождаются медвежата.', 'The polar bears of the Novosibirsk zoo. Cubs are born here regularly.'],
    ['N', 'Кожа у медведя чёрная, а шерсть прозрачная. Белым он только кажется.', 'A polar bear has black skin and transparent fur. It only looks white.'],
  ],
  keeper: [
    ['Z', 'Вы к Виктору Степановичу? Он каждую среду приходит, медведей рисует.', 'You are looking for Viktor Stepanovich? Every Wednesday he is here. He draws the bears.', { s: 'two' }],
    ['N', 'Он здесь?', 'Is he here?', { s: 'm' }],
    ['Z', 'Только что ушёл. Решил, что вы заблудились, и пошёл встречать вас к остановке. Через лес, на лыжах.', 'He went away just now. He thinks you are lost. He went to meet you at the bus stop. Through the forest, on skis.', { s: 'a' }],
    ['N', 'А я приехал с другой стороны.', 'And I came from the other side.', { s: 'm' }],
    ['Z', 'Возьмите лыжи в прокате, лыжня одна. Только он быстрый.', 'Take skis at the hire desk. There is only one track. But he is fast.', { s: 'a', g: 'point' }],
  ],
  lost: [
    ['N', 'Уехал. Автобус тронулся прямо передо мной.', 'He is gone. The bus pulled away right in front of me.', { s: 'm' }],
    ['N', 'Подождите… Это мой блокнот. Он выронил мой блокнот.', 'Wait… That is my notebook. He dropped my notebook.', { s: 'm' }],
  ],
  note3: [
    ['N', 'Завтра в двенадцать, у метромоста. Он сам записал.', 'Tomorrow at twelve, by the metro bridge. He wrote it down himself.', { s: 'm' }],
  ],
  eve: [
    ['T', 'Садитесь. Сегодня Старый Новый год.', 'Sit down, please. Today is Old New Year.'],
    ['N', 'Я читал о нём, но так и не понял.', 'I have read about it, but I never understood it.'],
    ['K', 'Раньше жили по другому календарю. Новый год сдвинулся, а старый решили не отменять.', 'We used to have a different calendar. New Year\'s Day moved, and people decided to keep the old one too.'],
    ['N', 'У нас тринадцатого января выносят ёлку. Праздники кончились.', 'In Sweden we throw out the tree on the thirteenth of January. The holidays are over.'],
    ['T', 'Вот вареники. В некоторых начинка с секретом, это такая примета. Берите любой.', 'These are vareniki. In some of them there is a secret. It is our tradition. Take any one.'],
    { q: ['Какой вареник взять?', 'Which dumpling?'], o: [
      [['С краю', 'The one on the edge'], [{ f: 'fort1' }, ['T', 'Нитка. Это к дороге.', 'A thread. It means a road.'], ['N', 'Завтра вечером. Если найду паспорт.', 'Tomorrow evening. If I find my passport.']]],
      [['Самый большой', 'The biggest one'], [{ f: 'fort2' }, ['T', 'Монета. Это к деньгам.', 'A coin. It means money.'], ['N', 'Хорошо, что я не стал глотать целиком.', 'It is a good thing I did not swallow it whole.']]],
      [['Самый кривой', 'The crooked one'], [{ f: 'fort3' }, ['T', 'Горошина. Это к новым друзьям.', 'A pea. It means new friends.'], ['K', 'Кривой, кстати, я лепил.', 'I made the crooked one, by the way.']]]] },
    ['N', 'Антонина Павловна, можно я вас сниму?', 'Antonina Pavlovna, may I film you?'],
    ['T', 'Меня? У вас же канал про поезда.', 'Me? But your channel is about trains.'],
    ['N', 'Да. И людей в нём почти нет.', 'It is. And there are hardly any people in it.'],
    { q: ['О чём спросить Антонину Павловну?', 'What to ask Antonina Pavlovna?'], o: [
      [['О работе', 'About her work'], [{ f: 'ask1' }, ['T', 'Тридцать один год водила трамвай, тринадцатый маршрут. Выезжаешь в пять утра, город пустой, снег никто ещё не трогал.', 'Thirty-one years I drove a tram, number thirteen. You start at five in the morning. The city is empty, and nobody has walked on the snow.'], ['T', 'Едешь и знаешь, что ты сегодня первая.', 'You drive, and you know: today you are the first.']]],
      [['Об открытии метро', 'About the opening of the metro'], [{ f: 'ask2' }, ['T', 'Январь восемьдесят шестого. Очередь стояла на улице, мороз, а никто не уходил.', 'January, eighty-six. People stood in the street, it was very cold, and nobody went home.'], ['T', 'Мы с мужем проехали через мост, вышли, перешли на другую сторону и поехали обратно. И так три раза.', 'My husband and I went over the bridge, got out, crossed the platform and went back. Three times.']]]] },
    { w: 1.6 },
    ['K', 'Ба, ты мне этого никогда не рассказывала.', 'Gran, you never told me that.', { r: 1 }],
    ['T', 'Так ты не спрашивал.', 'You never asked.', { r: 1 }],
    ['T', 'Ешьте, пожалуйста, остынет.', 'Eat, please. It is getting cold.'],
  ],
  // ------------------------------------------------------------ 14 January
  film6: [
    ['N', 'Метромост через Обь. Две тысячи сто сорок пять метров, самый длинный метромост в мире.', 'The metro bridge over the Ob. Two thousand one hundred and forty-five metres, the longest metro bridge in the world.'],
    ['N', 'Он закрытый, как тоннель. Внутри ни снега, ни ветра.', 'It is closed in like a tunnel. No snow and no wind inside.'],
  ],
  crew: [
    ['J', 'Смотри, Лида, это же швед из ролика. С горки.', 'Look, Lida, it is the Swede from the video. The one on the slide.', { s: 'two', r: 1 }],
    ['N', 'Здравствуйте. Я ищу Виктора Степановича Беляева.', 'Hello. I am looking for Viktor Stepanovich Belyaev.', { s: 'm' }],
    ['I', 'Мы тоже его ждём. Каждый год четырнадцатого января встречаемся здесь, в полдень. Мы этот мост строили.', 'We are waiting for him too. Every year, the fourteenth of January, twelve o\'clock, we meet here. We built this bridge.', { s: 'a', who: 'I' }],
    ['I', 'Виктор ни разу не опоздал. Звоню ему, а телефон выключен.', 'Viktor was never late. I call him, but his phone is off.', { s: 'a', who: 'I' }],
    ['N', 'Он разрядился. Его зарядка у меня, с позавчерашнего дня.', 'It is dead. I have had his charger since the day before yesterday.', { s: 'm' }],
    ['J', 'Живёт он один, на левом берегу, у площади Маркса. Дом мы не знаем, он всё сам к нам ездит.', 'He lives alone, on the left bank, near Karl Marx Square. We do not know the house. He always comes to us.', { s: 'a', who: 'J' }],
    ['N', 'Я съезжу и найду его.', 'I will go and find him.', { s: 'm' }],
    ['I', 'Метро отсюда идёт прямо по мосту, до «Площади Маркса» три остановки. Мы подождём.', 'The metro goes from here over the bridge. Three stops, Ploshchad Marksa. We will wait.', { s: 'a', who: 'I', g: 'point' }],
  ],
  ask1: [
    ['N', 'Простите, вы не видели мужчину с таким же рюкзаком, как у меня?', 'Excuse me, have you seen a man with a backpack like mine?', { s: 'two' }],
    ['Y', 'Пожилой, в вязаной шапке? Видела, я тут с утра стою. Он сильно хромал.', 'An old man, in a knitted hat? Yes, I am here since morning. He was walking very badly.', { s: 'a' }],
    ['Y', 'Спросите мужчину у кофейни, за ёлкой. Он с ним разговаривал.', 'Ask the man by the coffee shop, behind the tree. He talked to him.', { s: 'a', g: 'point' }],
  ],
  ask2: [
    ['N', 'Вы сегодня говорили с человеком, у которого синий рюкзак?', 'Did you talk to a man with a blue backpack today?', { s: 'two' }],
    ['P', 'Говорил. Он хотел спуститься в метро, а с больной ногой по лестнице никак. Я предложил вызвать врача, отказался.', 'Yes. He wanted to go down to the metro, but with his leg he can\'t do the stairs. I said, let\'s call a doctor. He said no.', { s: 'a' }],
    ['P', 'Сказал, что его ждут. Сосед его там, у ёлки, с санками. Он подскажет.', 'He said that people are waiting for him. His neighbour is there by the tree, with a sled. Ask him.', { s: 'a', g: 'point' }],
  ],
  ask3: [
    ['N', 'Здравствуйте. Вы сосед Виктора Степановича?', 'Hello. Are you Viktor Stepanovich\'s neighbour?', { s: 'two' }],
    ['O', 'Сосед. Второй час зову его домой. Санки привёз, а он не садится. Упрямый! Вон он, на скамейке.', 'Yes, the neighbour. More than one hour I tell him: go home. I brought a sled, and he will not sit on it. There he is, on the bench.', { s: 'a', g: 'point' }],
  ],
  belyaev: [
    ['N', 'Виктор Степанович?', 'Viktor Stepanovich?', { s: 'two' }],
    ['B', 'Нильс Экберг! Третий день вас ищу.', 'Nils Ekberg! Three days I am looking for you.', { s: 'a' }],
    ['N', 'А я вас. Что с ногой?', 'And I for you. What happened to your leg?', { s: 'm' }],
    ['B', 'Подвернул. Вчера в лесу за мной гнался какой-то верзила в тулупе. Шапка на ушах, я разобрал только «рюкзак». Ну, думаю, отнимет.', 'I twisted it. Yesterday in the forest a very big man in a sheepskin ran after me. My hat was on my ears, I heard only one word: backpack. I thought, he wants to take it.', { s: 'a' }],
    { w: 2, s: 'm' },
    ['N', 'Это был я.', 'That was me.', { s: 'm' }],
    { w: 1.6, s: 'a' },
    ['B', 'Хорошо идёте. Я еле оторвался.', 'You ski well. It was hard to get away.', { s: 'a' }],
    { f: 'swap' }, { w: 1.4, s: 'two' },
    ['B', 'Вот этот ваш. Я повязал на него красную ленту, чтобы больше не перепутать.', 'This one is yours. I tied a red ribbon on it, so we do not mix them again.', { s: 'two', g: 'point' }],
    ['B', 'Паспорт, билет, всё на месте. На вокзал не сдал: документы надо отдавать в руки.', 'Passport, ticket, all is here. I did not leave it at the station. A passport you must give from hand to hand.', { s: 'a' }],
    ['N', 'Ваши друзья ждут у моста. Поедем, я вызову такси.', 'Your friends are waiting by the bridge. Let us go, I will call a taxi.', { s: 'm' }],
    ['B', 'А ваш поезд?', 'And your train?', { s: 'a' }],
    ['N', 'В восемнадцать двадцать. Ещё есть время.', 'At eighteen twenty. There is still time.', { s: 'm' }],
  ],
  reunion: [
    ['I', 'Витя! Мы уже думали, что случилось.', 'Vitya! We were starting to think something had happened.', { s: 'two', r: 1 }],
    ['B', 'Случилось. Знакомьтесь, это Нильс. Это он за мной по лесу бежал.', 'It did. Meet Nils. He is the one who chased me through the forest.', { s: 'a', who: 'B', r: 1 }],
    ['N', 'Можно я сниму вас вместе? На фоне моста.', 'May I film you together? With the bridge behind you.', { s: 'm' }],
  ],
  film7: [
    ['N', 'Это люди, которые построили метромост. Лидия Сергеевна чертила опоры, Борис варил металл.', 'These are the people who built the metro bridge. Lidiya Sergeyevna drew the piers, Boris welded the steel.'],
    ['N', 'Виктор Степанович укладывал рельсы. И ехал здесь самым первым поездом.', 'Viktor Stepanovich laid the rails. And he rode here on the very first train.'],
  ],
  time: [
    ['B', 'Нильс, а сколько времени?', 'Nils, what time is it?', { s: 'a', who: 'B' }],
    ['N', 'Семнадцать сорок пять.', 'A quarter to six.', { s: 'm', g: 'watch' }],
    ['B', 'Такси не берите: снегопад, весь центр стоит в пробке. Только метро, «Речной вокзал» вот он, рядом. До «Красного проспекта», там переход на «Сибирскую» и одна остановка до вокзала.', 'Do not take a taxi. Big snow, the whole centre is one traffic jam. Only the metro, Rechnoy Vokzal is right here. To Krasny Prospekt, there you change to Sibirskaya, and one more stop to the station.', { s: 'a', who: 'B' }],
    ['N', 'Спасибо вам. За всё.', 'Thank you. For everything.', { s: 'm' }],
    ['B', 'Бегите. Я положил вам в рюкзак один рисунок, посмотрите в поезде.', 'Run! I put a drawing in your backpack. Look at it in the train.', { s: 'two', g: 'wave' }],
  ],
  runT: [['N', 'Полчаса. «Речной вокзал», поезд в сторону «Заельцовской».', 'Half an hour. Rechnoy Vokzal, the train to Zayeltsovskaya.']],
  runX: [['N', '«Красный проспект». Теперь переход на «Сибирскую».', 'Krasny Prospekt. Now the passage to Sibirskaya.']],
  runY: [['N', 'Одна остановка до вокзала.', 'One stop to the station.']],
  runZ: [['N', 'Вокзал! Первый путь.', 'The station! Platform one.']],
  plat: [
    { f: 'late' },
    ['N', 'Вот паспорт. И билет.', 'Here is my passport. And my ticket.', { s: 'm' }],
    ['C', 'Экберг… Это про вас звонила Галина, с московского поезда? Нашли, значит. Место двадцать три.', 'Ekberg… Galina from the Moscow train called about you? So, you found it. Seat twenty-three.', { s: 'a', who: 'C' }],
    ['T', 'Нильс! Это вам в дорогу: пирожки и носки.', 'Nils! This is for the road. Pies and socks.', { s: 'a', who: 'T', g: 'point' }],
    ['N', 'Антонина Павловна, а тулуп?', 'Antonina Pavlovna, and the sheepskin?', { s: 'm' }],
    ['T', 'Вернёте, когда снова приедете.', 'You will give it back when you come again.', { s: 'a', who: 'T' }],
    ['K', 'А как назовёте фильм?', 'And what will you call the film?', { s: 'a', who: 'K' }],
    { q: ['Как назвать фильм?', 'What will you call the film?'], o: [
      [['Стоянка два дня', 'A Two-Day Stop'], [{ f: 'name1' }, ['K', 'Честно. И по-железнодорожному.', 'Honest. And it sounds like a railway.', { s: 'a', who: 'K' }]]],
      [['Мост', 'The Bridge'], [{ f: 'name2' }, ['K', 'Виктору Степановичу понравится.', 'Viktor Stepanovich will like that.', { s: 'a', who: 'K' }]]],
      [['Чужой рюкзак', 'Somebody Else\'s Backpack'], [{ f: 'name3' }, ['K', 'Вот это я бы сразу открыл.', 'Now that I would click on at once.', { s: 'a', who: 'K' }]]]] },
    ['C', 'Заходите, отправляемся.', 'Please get in, we are leaving.', { s: 'two' }],
    ['N', 'До свидания! Спасибо!', 'Goodbye! Thank you!', { s: 'm', g: 'wave' }],
  ],
  last: [['N', 'Это был Новосибирск.', 'That was Novosibirsk.'], ['N', 'Следующая станция — Красноярск.', 'The next stop is Krasnoyarsk.']],
  // the end of the film itself, to the camera
  subscribe: [
    ['N', 'Если вам понравился этот фильм, подписывайтесь на мой канал и ставьте лайк.', 'If you liked this film, subscribe to my channel and give it a like.'],
    ['N', 'И пишите в комментариях, куда мне поехать дальше. Я читаю всё.', 'And write in the comments where I should go next. I read them all.'],
    ['N', 'До встречи в следующем видео. Пока!', 'See you in the next video. Bye!'],
  ],
};
// the conductor at the end: in time or not
export const LATE = {
  ok: [['C', 'Успели. Паспорт и билет, пожалуйста.', 'You are in time. Passport and ticket, please.', { s: 'a', who: 'C' }]],
  late: [['C', 'Вам повезло: задерживаемся на десять минут, снег. Паспорт и билет, пожалуйста.', 'You are lucky. We are ten minutes late, because of the snow. Passport and ticket, please.', { s: 'a', who: 'C' }]],
};
// short remarks on the way
export const BARK = {
  slip: [['Держусь.', 'I am still up.'], ['Осторожно!', 'Look out!']],
  ski: [['Виктор Степанович!', 'Viktor Stepanovich!'], ['Подождите! У меня ваш рюкзак!', 'Wait! I have your backpack!'], ['Это я, Нильс!', 'It is me, Nils!'], ['Рюкзак! Ваш рюкзак!', 'The backpack! Your backpack!']],
};
// what passers-by say when they have seen the video: [code, ru, en]; P a woman, X a man
export const CRY = { fame: [['P', 'Это вы с горки съехали? Нашли рюкзак?', 'Are you the man from the slide? Did you find the backpack?'], ['X', 'Удачи вам с паспортом!', 'Good luck with the passport!'], ['P', 'Смотри, тот самый швед.', 'Look, it is that Swede.', { r: 1 }], ['X', 'Как спина после горки?', 'How is your back after the slide?']] };
// ------------------------------------------------------------ things that can be read
export const PACK = [
  ['ticket', ['Билет в оперу', 'Opera ticket'], ['«Щелкунчик», 12 января, 18:30. Ряд 7, место 12.', 'The Nutcracker, 12 January, 6:30 p.m. Row 7, seat 12.'], ['Это сегодня. Он придёт к театру, даже без билета.', 'That is today. He will come to the theatre, even without the ticket.']],
  ['charger', ['Зарядка для телефона', 'Phone charger'], ['Старая, от кнопочного аппарата.', 'An old one, for a phone with buttons.'], ['Телефон у него, а зарядка у меня. Скоро он будет без связи.', 'He has the phone, I have the charger. Soon nobody will be able to call him.']],
  ['photo', ['Фотография', 'Photograph'], ['На обороте: «Метромост, 1985. Наша бригада».', 'On the back: "The metro bridge, 1985. Our crew."'], ['Он строил мост. Этот мост есть и в моём плане.', 'He built the bridge. The same bridge is in my plan.']],
  ['album', ['Альбом для рисования', 'Sketchbook'], ['На каждой странице белый медведь.', 'A polar bear on every page.'], ['Он часто бывает в зоопарке.', 'He goes to the zoo a lot.']],
];
export const NOTES = {   // he writes in English too, with a dictionary; under it the translation
  1: [['Нильс!', 'Ваш рюкзак у меня, всё цело.', 'В вашем плане на 20:00 стоит ледовый городок. Буду ждать у входа.', 'Телефон у меня садится, а зарядка в моём рюкзаке, то есть у вас.', 'В. Беляев'], ['Nils!', 'Your backpack is with me, nothing is lost.', 'In your plan: 20:00, the ice town. I will wait at the entrance.', 'My phone is almost dead, and the charger is in my backpack. You have it.', 'V. Belyaev']],
  2: [['Нильс!', 'Ждал до 20:40, дольше не могу, мороз.', 'Завтра в 13:00 у вас зоопарк, белые медведи. Меня там все знают.', 'Паспорт ношу с собой.', 'В. Беляев'], ['Nils!', 'I waited until 20:40. More I cannot, it is very cold.', 'Tomorrow at 13:00 you have the zoo, the polar bears. Everybody knows me there.', 'Your passport is always with me.', 'V. Belyaev']],
  3: [['12.01, 18:00. Опера', '— был, ждал', '12.01, 20:00. Ледовый городок', '— был, замёрз', '13.01, 13:00. Зоопарк', '— был', '14.01, 12:00. Метромост', '— Буду обязательно! Собираемся всей бригадой, как каждый год.'], ['12.01, 18:00. The opera', '— I was there, waited', '12.01, 20:00. The ice town', '— I was there, froze', '13.01, 13:00. The zoo', '— I was there', '14.01, 12:00. The metro bridge', '— I will be there for sure! Our crew meets here every year.']],
  4: [['Нильсу от В. Беляева', 'Зоопарк, 13 января. Рисовал медведя, а у ограды стоял высокий человек в тулупе. Я думал, местный. Оказалось, вы.'], ['To Nils from V. Belyaev', 'The zoo, 13 January. I was drawing the bear. A tall man in a sheepskin stood by the fence. I thought he was a local man. It was you.']],
};
// what appears under the finished film
export const NOTE = { end: [['maja_ekberg', 'Первый твой фильм, где люди разговаривают. Сделай ещё.', 'Your first film where people talk. Make more.'], ['kostya_nsk', 'Экзамен сдал.', 'I passed the exam.'], ['lidiya_most', 'Показала внукам. Спасибо.', 'I showed it to my grandchildren. Thank you.'], ['zoo_nsk', 'Виктор Степанович опять приходил рисовать. Нога прошла.', 'Viktor Stepanovich came to draw again. His leg is better.']] };
