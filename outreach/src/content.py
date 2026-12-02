# -*- coding: utf-8 -*-
# Shared content: scripts (4 dialects), problems, playbook. Western digits everywhere on purpose.
DIALECTS = ["AR-LB", "AR-GULF", "AR-EG", "EN"]
DIALECT_LABEL = {
 "AR-LB": "Lebanese / لبناني",
 "AR-GULF": "Gulf + Iraq (neutral polite) / خليجي-عراقي مهذّب",
 "AR-EG": "Egyptian / مصري",
 "EN": "English",
}

# problem phrases: completes "I noticed that ..."  (order = Leads problem columns)
PROBLEM_NAMES = ["Bio unclear", "No organised highlights", "Posts look inconsistent", "Irregular posting", "No WhatsApp / order button"]
PROBLEM_AR = ["البايو غير واضح", "الهايلايت غير مرتبة", "شكل البوستات غير موحّد", "النشر غير منتظم", "ما في زر/رقم طلب"]
PROBLEMS = {
 "AR-LB": ["البايو مش واضح شو بتقدموا", "ما في هايلايت مرتبة (منيو/أسعار/تواصل)", "شكل البوستات مش موحّد", "النشر مش منتظم", "ما في زر واتساب أو رقم واضح للطلب", "في كم تفصيل صغير فيكن تحسّنوه بالصفحة"],
 "AR-GULF": ["البايو لا يوضّح ما تقدمونه بشكل مباشر", "الهايلايت غير مرتبة (المنيو/الأسعار/التواصل)", "شكل المنشورات غير موحّد", "النشر غير منتظم", "لا يوجد زر واتساب أو رقم واضح للطلب", "هناك تفاصيل بسيطة يمكن تحسينها في الحساب"],
 "AR-EG": ["البايو مش واضح بتقدموا إيه", "مفيش هايلايت مترتبة (منيو/أسعار/تواصل)", "شكل البوستات مش موحّد", "النشر مش منتظم", "مفيش زرار واتساب أو رقم واضح للطلب", "فيه كام تفصيلة صغيرة تحسّنوها في الصفحة"],
 "EN": ["your bio doesn't clearly say what you offer", "your highlights aren't organised (menu / prices / contact)", "your posts don't share one consistent look", "you don't post regularly", "there's no clear WhatsApp button or order number", "there are a few small things that could improve the page"],
}

# (key, title_en, title_ar, when, {dialect: text})
SCRIPTS = [
 ("1A", "FIRST MESSAGE - WhatsApp", "أول رسالة - واتساب", "Day 0. Text only. No PDF, no link, no price.", {
  "AR-LB": "مرحبا {name} 👋\nأنا {me}، بظبّط صفحات إنستغرام للمحلات والشركات.\nشفت صفحتكن ({handle}) وشغلكن حلو، بس لاحظت إنو {problem}.\nهالشي ممكن يخلّي الزبون يتردد قبل ما يحكيكن.\nبقدر ظبّطلكن ياه خلال يومين وبسعر بيبلّش من 5$. بتحبوا ابعتلكن 3 أمثلة قبل/بعد؟\nوإذا مش مهتمين قولولي وما بعيد بزعجكن 🙏",
  "AR-GULF": "السلام عليكم {name} 👋\nمعكم {me}، أرتّب حسابات إنستغرام للمحلات والشركات.\nشفت حسابكم ({handle}) وأعجبني شغلكم، لكن لاحظت أن {problem}.\nوهذا ممكن يجعل العميل يتردد قبل أن يتواصل معكم.\nأقدر أرتّبه لكم خلال يومين وبسعر يبدأ من 5$. تحبون أرسل لكم 3 أمثلة قبل وبعد؟\nوإذا ما يناسبكم، أخبروني وما أكرر عليكم 🙏",
  "AR-EG": "أهلاً {name} 👋\nأنا {me}، بظبّط صفحات إنستجرام للمحلات والشركات.\nشوفت صفحتكم ({handle}) وشغلكم حلو، بس لاحظت إن {problem}.\nوده ممكن يخلّي العميل يتردد قبل ما يكلمكم.\nأقدر أظبطها لكم في يومين وبسعر يبدأ من 5$. تحبوا أبعتلكم 3 أمثلة قبل وبعد؟\nولو مش مهتمين قولولي وماكررش عليكم 🙏",
  "EN": "Hi {name} 👋\nI'm {me} - I fix Instagram pages for local businesses.\nI came across {handle} and really like your work, but I noticed that {problem}.\nThat can make customers hesitate before contacting you.\nI can fix it within 2 days, with prices starting from $5. Would you like me to send 3 before/after examples?\nIf it's not for you, just tell me and I won't bother you again 🙏"}),
 ("1B", "FIRST MESSAGE - Instagram DM (short)", "أول رسالة - DM إنستغرام (قصيرة)", "Use when there is no phone number. Engage (follow + 3 likes + 1 real comment) 24-48h before.", {
  "AR-LB": "هاي {name} 👋 شفت صفحتكن وشغلكن حلو. لاحظت إنو {problem}. بقدر ظبّطلكن ياها بيومين (من 5$)، بتحبوا ابعتلكن 3 أمثلة قبل/بعد؟",
  "AR-GULF": "هلا {name} 👋 شفت حسابكم وأعجبني شغلكم. لاحظت أن {problem}. أقدر أرتّبه لكم خلال يومين (من 5$)، تحبون أرسل 3 أمثلة قبل وبعد؟",
  "AR-EG": "أهلاً {name} 👋 شوفت صفحتكم وشغلكم حلو. لاحظت إن {problem}. أقدر أظبطها في يومين (من 5$)، تحبوا أبعتلكم 3 أمثلة قبل وبعد؟",
  "EN": "Hi {name} 👋 loved your page. I noticed that {problem}. I can fix it in 2 days (from $5) - want 3 before/after examples?"}),
 ("2", "FOLLOW-UP 1", "متابعة 1", "2 days after the first message, only if no reply.", {
  "AR-LB": "مرحبا {name}، بس حبيت تتأكدوا إنو وصلتكن رسالتي 🙂 بتحبوا ابعتلكن الأمثلة؟ ما في أي التزام.",
  "AR-GULF": "السلام عليكم {name}، أحببت فقط التأكد من وصول رسالتي 🙂 تحبون أرسل لكم الأمثلة؟ بدون أي التزام.",
  "AR-EG": "أهلاً {name}، حبيت بس أتأكد إن رسالتي وصلتكم 🙂 تحبوا أبعتلكم الأمثلة؟ من غير أي التزام.",
  "EN": "Hi {name}, just making sure my message reached you 🙂 Shall I send the examples? No commitment."}),
 ("3", "FOLLOW-UP 2 (free tip)", "متابعة 2 (نصيحة مجانية)", "4 days after follow-up 1. Give value, no pressure.", {
  "AR-LB": "{name}، نصيحة مجانية لصفحتكن: حطوا بالبايو شو بتقدموا + المنطقة + طريقة الطلب (واتساب) بـ3 أسطر، بتفرق كتير مع الزبون الجديد 👍 وإذا بتحبوا بساعدكن فيها.",
  "AR-GULF": "{name}، نصيحة مجانية لحسابكم: اكتبوا في البايو ما تقدمونه + المنطقة + طريقة الطلب (واتساب) في 3 أسطر، فهي تفرق كثيراً مع العميل الجديد 👍 وإذا تحبون أساعدكم فيها.",
  "AR-EG": "{name}، نصيحة ببلاش لصفحتكم: اكتبوا في البايو بتقدموا إيه + المنطقة + طريقة الطلب (واتساب) في 3 سطور، بتفرق كتير مع العميل الجديد 👍 ولو تحبوا أساعدكم فيها.",
  "EN": "{name}, a free tip for your page: put what you offer + your area + how to order (WhatsApp) in 3 lines in your bio. It makes a big difference for new customers 👍 Happy to help if you'd like."}),
 ("4", "FOLLOW-UP 3 (polite last message)", "متابعة 3 (آخر رسالة)", "7 days after follow-up 2. Then STOP. Status = No Reply.", {
  "AR-LB": "{name}، هيدي آخر رسالة مني حتى ما زعجكن 🙏 رسالتي بتبقى هون، وإذا يوم احتجتوا تظبّطوا الصفحة بس قولولي. بالتوفيق لشغلكن!",
  "AR-GULF": "{name}، هذه آخر رسالة مني حتى لا أزعجكم 🙏 رسالتي تبقى عندكم، وإذا احتجتم لترتيب الحساب في أي وقت أخبروني. بالتوفيق لكم!",
  "AR-EG": "{name}، دي آخر رسالة مني عشان ما أزعجكمش 🙏 رسالتي هتفضل عندكم، ولو احتجتوا تظبطوا الصفحة في أي وقت قولولي. بالتوفيق!",
  "EN": "{name}, this is my last message so I don't bother you 🙏 My offer stays open - if you ever want your page tidied up, just message me. Best of luck!"}),
 ("5", "THEY SAID YES -> send catalogue", "قالوا أكيد -> بتبعت الكاتالوج", "Send the PDF catalogue + a screenshot of THEIR page with 3 problems circled. Ask ONE question.", {
  "AR-LB": "تكرم عينك 🙌 هيدي 3 أمثلة قبل/بعد (الكاتالوج). قولولي شو نوع شغلكن وشو أهم شي بدكن الصفحة تعملّكن (طلبات أكتر؟ شكل أحلى؟) وبقترح عليكن الأنسب.",
  "AR-GULF": "أبشروا 🙌 هذه 3 أمثلة قبل وبعد (الكتالوج). أخبروني ما نوع نشاطكم وما أهم هدف تريدونه من الصفحة (طلبات أكثر؟ مظهر أفضل؟) وأقترح عليكم الأنسب.",
  "AR-EG": "تحت أمركم 🙌 دي 3 أمثلة قبل وبعد (الكتالوج). قولولي نشاطكم إيه وأهم حاجة عايزين الصفحة تعملها (طلبات أكتر؟ شكل أحلى؟) وأقترح عليكم الأنسب.",
  "EN": "Of course 🙌 here are 3 before/after examples (the catalogue). Tell me what your business does and what matters most (more orders? a better look?) and I'll suggest the best fit."}),
 ("6", "THEY ASK: 'HOW MUCH?'", "سألوا: 'كم السعر؟'", "Keep numbers consistent with the Menu / Packages sheets. Never send price without a question back.", {
  "AR-LB": "الأسعار بتبلّش من 5$ حسب الخدمة، وفي باقات أوفر (التفاصيل بالكاتالوج). بحب إطّلع على الصفحة بالأول وخبّركن بالضبط شو بتحتاج وكم بيكلّف. شو أهم شي بدكن ياه؟",
  "AR-GULF": "الأسعار تبدأ من 5$ حسب الخدمة، وفيه باقات أوفر (التفاصيل في الكتالوج). أحب أطّلع على الحساب أولاً وأخبركم بالضبط بما تحتاجه الصفحة وبالتكلفة. ما أهم شيء تريدونه؟",
  "AR-EG": "الأسعار بتبدأ من 5$ حسب الخدمة، وفيه باقات أوفر (التفاصيل في الكتالوج). أحب أبص على الصفحة الأول وأقولكم بالظبط محتاجة إيه والتكلفة. إيه أهم حاجة عايزينها؟",
  "EN": "Prices start from $5 depending on the service, with better-value packages (details in the catalogue). I'd like to look at your page first and tell you exactly what it needs and the cost. What matters most to you?"}),
 ("7", "OBJECTION: 'It's expensive'", "اعتراض: 'غالي'", "Reduce the first step, don't drop the price.", {
  "AR-LB": "أكيد، مفهوم 🙏 الفكرة إنو ما بتدفعوا شي كبير من الأول: منبلّش بخدمة صغيرة (مثلاً البروفايل بس) وبتشوفوا النتيجة، وإذا عجبتكن منكمّل. شو رأيكن؟",
  "AR-GULF": "مفهوم تماماً 🙏 الفكرة أنكم لا تدفعون مبلغاً كبيراً من البداية: نبدأ بخدمة صغيرة (مثلاً البروفايل فقط) وتشاهدون النتيجة، وإذا أعجبتكم نكمل. ما رأيكم؟",
  "AR-EG": "مفهوم جداً 🙏 الفكرة إنكم مش هتدفعوا مبلغ كبير من الأول: نبدأ بخدمة صغيرة (مثلاً البروفايل بس) وتشوفوا النتيجة، ولو عجبتكم نكمل. رأيكم إيه؟",
  "EN": "Totally understand 🙏 You don't need to commit to much upfront: we start with one small service (e.g. just the profile), you see the result, and continue only if you like it. What do you think?"}),
 ("8", "OBJECTION: 'I'll think about it'", "اعتراض: 'رح فكّر'", "Find the real blocker.", {
  "AR-LB": "أكيد، خدوا وقتكن 🙏 بس قولولي شو الشي اللي بدكن تفكروا فيه (السعر؟ الوقت؟ النتيجة؟) لأنو يمكن بقدر وضّحه هلأ وتوفّروا وقتكن.",
  "AR-GULF": "بالتأكيد، خذوا وقتكم 🙏 ولكن أخبروني ما الذي تفكرون فيه (السعر؟ المدة؟ النتيجة؟) فربما أستطيع توضيحه الآن وتوفّرون وقتكم.",
  "AR-EG": "أكيد، خدوا وقتكم 🙏 بس قولولي إيه اللي بتفكروا فيه (السعر؟ المدة؟ النتيجة؟) يمكن أقدر أوضّحه دلوقتي وتوفّروا وقتكم.",
  "EN": "Of course, take your time 🙏 Just tell me what you're thinking about (price? timing? results?) - maybe I can clear it up now and save you time."}),
 ("9", "OBJECTION: 'I already have someone'", "اعتراض: 'عندنا حدا'", "Don't attack the other person. Offer a free written review.", {
  "AR-LB": "كتير منيح 👌 بقدر ببعتلكن مراجعة مجانية للصفحة (ملاحظات مكتوبة)، وبتستفيدوا منها مع أي حدا بتشتغلوا معه. بتحبوا؟",
  "AR-GULF": "ممتاز 👌 يمكنني إرسال مراجعة مجانية للحساب (ملاحظات مكتوبة) تستفيدون منها مع أي جهة تتعاملون معها. تحبون ذلك؟",
  "AR-EG": "ده حلو 👌 أقدر أبعتلكم مراجعة مجانية للصفحة (ملاحظات مكتوبة) تستفيدوا بيها مع أي حد بتشتغلوا معاه. تحبوا؟",
  "EN": "Great 👌 I can send you a free written review of your page that you can use with anyone you work with. Would you like that?"}),
 ("10", "CLOSING + PAYMENT", "إغلاق الصفقة + الدفع", "Orders up to $15: 100% upfront. Above $15: 50% upfront, 50% on delivery. Start work after the payment. Edit payment methods to what you really use.", {
  "AR-LB": "تمام 🙌 للبدء: منتفق على الخدمة والسعر، 50% مقدّم والباقي عند التسليم. بحتاج منكن: اسم الصفحة، اللوغو (إذا في)، ورقم الواتساب للطلبات. التسليم خلال 24-48 ساعة. كيف بتحبوا تدفعوا؟ (كاش / Whish / OMT / تحويل)",
  "AR-GULF": "ممتاز 🙌 للبدء: نتفق على الخدمة والسعر، دفعة مقدّمة 50% والباقي عند التسليم. أحتاج منكم: اسم الحساب، الشعار (إن وجد)، ورقم الواتساب المخصص للطلبات. التسليم خلال 24-48 ساعة. ما طريقة الدفع المناسبة لكم؟ (تحويل بنكي / STC Pay / غيره)",
  "AR-EG": "تمام 🙌 للبدء: نتفق على الخدمة والسعر، ودفعة مقدمة 50% والباقي عند التسليم. المطلوب منكم: اسم الصفحة، اللوجو (لو موجود)، ورقم الواتساب للطلبات. التسليم في 24-48 ساعة. تحبوا تدفعوا إزاي؟ (فودافون كاش / إنستاباي / تحويل)",
  "EN": "Great 🙌 To start: we agree the service and price, 50% upfront and the rest on delivery. I need: page name, logo (if any), and the WhatsApp number for orders. Delivery within 24-48 hours. How would you like to pay? (cash / bank transfer / local wallet)"}),
 ("11", "AFTER DELIVERY: review + upsell", "بعد التسليم: تقييم + خدمة إضافية", "Ask for permission before showing their page anywhere.", {
  "AR-LB": "خلصنا 🎉 شوفوا الصفحة وقولولي إذا بدكن أي تعديل (عندكن تعديلين مجاناً). وإذا عجبكن الشغل، بتسمحولي حط صورة من الصفحة بمعرضي وتكتبولي تقييم بسيط؟ وبقدر كمان أعملكن خطة محتوى 30 يوم عشان الصفحة تضل شغّالة 👌",
  "AR-GULF": "تم 🎉 تفضلوا بمراجعة الحساب وأخبروني بأي تعديل (لديكم تعديلان مجانيان). وإذا أعجبكم العمل، هل تسمحون لي بعرض صورة للصفحة في أعمالي وكتابة تقييم بسيط؟ ويمكنني أيضاً إعداد خطة محتوى 30 يوماً لتبقى الصفحة نشطة 👌",
  "AR-EG": "خلصنا 🎉 اتفرجوا على الصفحة وقولولي لو عايزين أي تعديل (ليكم تعديلين مجاناً). ولو عجبكم الشغل، تسمحوا لي أحط صورة من الصفحة في معرض أعمالي وتكتبوا تقييم بسيط؟ وأقدر كمان أعمل لكم خطة محتوى 30 يوم عشان الصفحة تفضل شغّالة 👌",
  "EN": "Done 🎉 Please check the page and tell me if you want any edits (2 free revisions included). If you like the work, may I show a screenshot in my portfolio and could you leave a short review? I can also prepare a 30-day content plan to keep the page active 👌"}),
 ("12", "REFERRAL ASK", "طلب ترشيح", "Send 3-7 days after delivery, when they are happy.", {
  "AR-LB": "بما إنو عجبكن الشغل، بتعرفوا حدا عندو محل أو صفحة بدها تتظبّط؟ كل حدا بترشحوه بتاخدوا خصم 10% عالخدمة الجاية 🙏",
  "AR-GULF": "بما أن العمل أعجبكم، هل تعرفون صاحب نشاط يحتاج لترتيب حسابه؟ لكل شخص ترشحونه ستحصلون على خصم 10% على الخدمة القادمة 🙏",
  "AR-EG": "بما إن الشغل عجبكم، تعرفوا حد عنده محل أو صفحة محتاجة تتظبط؟ كل حد ترشحوه هتاخدوا خصم 10% على الخدمة الجاية 🙏",
  "EN": "Since you liked the work, do you know anyone with a business page that needs fixing? For every referral you get 10% off your next service 🙏"}),
 ("14", "UPSELL after a $5 job", "عرض إضافي بعد خدمة 5$", "Send right after delivery, once they say they are happy. Start Me Up = $15 vs $18 separately.", {
  "AR-LB": "{name}، خلصنا 🎉 وطالما الصفحة صارت أحلى، بتحبوا نكمّل بباقة Start Me Up بـ15$ (بايو + صورة بروفايل + 5 هايلايت + اقتراح يوزرنيم) بدل 18$ إذا اشتريتوهن لحالهن؟",
  "AR-GULF": "{name}، تم التسليم 🎉 وما دامت الصفحة تحسّنت، تحبون نكمل بباقة Start Me Up بـ15$ (بايو + صورة بروفايل + 5 أيقونات + اقتراح يوزرنيم) بدل 18$ إذا اشتريتموها منفصلة؟",
  "AR-EG": "{name}، الشغل اتسلّم 🎉 وما دام الصفحة بقت أحلى، تحبوا نكمل بباقة Start Me Up بـ15$ (بايو + صورة بروفايل + 5 هايلايت + اقتراح يوزرنيم) بدل 18$ لو اشتريتوهم لوحدهم؟",
  "EN": "{name}, done 🎉 Now that the page looks better, would you like to continue with the Start Me Up package for $15 (bio + profile photo + 5 highlight covers + username ideas) instead of $18 if bought separately?"}),
 ("13", "VOICE NOTE (30 sec)", "فويس نوت (30 ثانية)", "Only after they replied. Voice builds trust fast. Speak slowly, smile.", {
  "AR-LB": "هاي {name}، أنا {me}. شكراً إنكن رديتوا. شفت صفحتكن ({handle}) وفي شغلتين صغار بيفرقوا كتير: البايو وطريقة الطلب. بقدر ظبّطلكن ياهن بيومين. بتحبوا ابعتلكن الأمثلة وبنحكي بالسعر؟",
  "AR-GULF": "السلام عليكم {name}، معكم {me}. شكراً لردكم. شفت حسابكم ({handle}) وفيه تفصيلتان بسيطتان تفرقان كثيراً: البايو وطريقة الطلب. أقدر أرتبهما خلال يومين. تحبون أرسل لكم الأمثلة ثم نتفق على السعر؟",
  "AR-EG": "أهلاً {name}، أنا {me}. شكراً إنكم رديتوا. شوفت صفحتكم ({handle}) وفيه حاجتين بسيطين بيفرقوا كتير: البايو وطريقة الطلب. أقدر أظبطهم في يومين. تحبوا أبعتلكم الأمثلة ونتفق على السعر؟",
  "EN": "Hi {name}, it's {me}. Thanks for replying. I looked at {handle} and there are two small things that make a big difference: the bio and the way to order. I can fix them in two days. Shall I send the examples and then we talk about the price?"}),
]

# Playbook: (section, [(EN, LB), ...])
PLAYBOOK = [
 ("1. REALITY CHECK / الحقيقة بدون تجميل", [
  ("No tool - including me - can give you a verified list of thousands of working WhatsApp numbers for Instagram pages. Bought or scraped lists are full of wrong numbers and get your number banned. This workbook is the machine to build YOUR OWN clean list fast (about 10 leads per 15 minutes).",
   "ما في أداة (ولا أنا) بتعطيك لائحة مضمونة بآلاف أرقام واتساب شغّالة لصفحات إنستغرام. اللوائح المشتراة أو المسحوبة أرقامها غلط وبتخلّي رقمك ينحظر. هالملف هو الطريقة لتبني لائحتك النضيفة بسرعة (حوالي 10 ليدز كل 15 دقيقة)."),
  ("200 clients is realistic over months, not weeks, from cold outreach alone. See the Funnel sheet: at ~35 messages/day the base-case ASSUMPTION gives roughly 15-20 clients a month. Referrals and monthly plans are what scale it - not more cold messages.",
   "200 زبون ممكن بس بأشهر مش بأسابيع إذا اعتمدت على الرسائل الباردة بس. شوف صفحة Funnel: بـ35 رسالة باليوم النتيجة المتوقعة (افتراض) حوالي 15-20 زبون بالشهر. الترشيحات والاشتراكات الشهرية هنّي اللي بيكبّروا الرقم، مش زيادة الرسائل."),
  ("Build proof first: fix 3 pages for friends / family / contacts (free or cheap) and keep real before/after + a written review. Without proof strangers will not trust you - especially in the Gulf.",
   "أول شي لازم يكون عندك إثبات: ظبّط 3 صفحات لمعارف أو أهل (مجاناً أو بسعر رمزي) واحتفظ بقبل/بعد حقيقي مع تقييم مكتوب. بلا إثبات ما حدا غريب رح يثق فيك، خصوصاً بالخليج."),
  ("The catalogue examples are SAMPLE DESIGNS you made for fictional brands. Call them 'sample designs' - never 'client results' - and do not claim they gained followers or sales. Replace them with real before/after (with permission) as soon as you have them.",
   "أمثلة الكاتالوج هي نماذج تصميم عملتها لبراندات وهمية. سمّيها 'نماذج تصميم' مش 'نتائج زباين' وما تقول إنها جابت متابعين أو مبيعات. بدّلها بقبل/بعد حقيقي (بإذن الزبون) أول ما يصير عندك."),
 ]),
 ("2. WHERE TO SEND WHAT / وين بتبعت شو", [
  ("Number is public (bio, Google Maps, their website) -> WhatsApp Business app -> send ONLY the first message (text). No PDF, no link, no price.",
   "الرقم ظاهر (بالبايو، Google Maps، موقعهم) ← واتساب بزنس ← أول رسالة نص بس. بلا PDF، بلا لينك، بلا سعر."),
  ("No number, only Instagram -> engage first (follow + like 3 posts + 1 real comment), wait 24-48h, then send the short DM version (script 1B).",
   "ما في رقم، إنستغرام بس ← تفاعل أول (فولو + 3 لايكات + تعليق حقيقي) ← انتظار 24-48 ساعة ← DM قصير (نص 1B)."),
  ("They answer 'yes / show me' -> send the catalogue PDF + a screenshot of THEIR page with 3 problems circled. Ask ONE question (script 5).",
   "إذا جاوبوا 'أكيد / ورجيني' ← الكاتالوج PDF + سكرين شوت لصفحتهم مع 3 مشاكل مدوّرة ← سؤال واحد بس (نص 5)."),
  ("Interested but hesitating -> 30-second voice note (script 13), then offer a 5-minute call.",
   "مهتمين بس مترددين ← فويس نوت 30 ثانية (نص 13) ← بعدين اقتراح مكالمة 5 دقايق."),
  ("No reply after 3 follow-ups (days 0, 2, 6, 13) -> STOP. Mark 'No Reply'. Try again after 60 days with a different angle.",
   "ما في جواب بعد 3 متابعات (أيام 0، 2، 6، 13) ← وقف. حط 'No Reply'. جرّب كمان مرة بعد 60 يوم بزاوية تانية."),
  ("Gulf / Iraq leads: prefer Instagram DM first, formal and polite tone; move to WhatsApp once they reply. Arabic first for Saudi/Kuwait unless their page is in English.",
   "ليدز الخليج والعراق: الأفضل DM على إنستغرام أول شي بأسلوب مؤدّب ورسمي شوي، وبعد ما يردّوا بتنقل عالواتساب. العربي أول شي للسعودية والكويت إلا إذا صفحتهم بالإنكليزي."),
 ]),
 ("3. DAILY ROUTINE (~2 hours) / الروتين اليومي", [
  ("15 min - Follow-ups due today (Dashboard shows the number; filter Leads by Next Follow-up).", "15 دقيقة - المتابعات المستحقة اليوم (الداشبورد بيعطيك الرقم، فلتر حسب Next Follow-up)."),
  ("45 min - Research 25-30 new leads: open a row in Hunt Plan -> Google Maps / hashtag link -> fill Leads (name, handle, phone, 1-3 problems).", "45 دقيقة - بحث عن 25-30 ليد جديد: افتح صف من Hunt Plan ← رابط Google Maps / هاشتاغ ← عبّي Leads (الاسم، الهاندل، الرقم، 1-3 مشاكل)."),
  ("30 min - Send 25-35 first messages: copy from the 'Message to copy' column (already personalised). Mix WhatsApp and DM.", "30 دقيقة - ابعت 25-35 رسالة أولى: انسخ من عمود 'Message to copy' (جاهزة ومخصّصة). وزّع بين واتساب و DM."),
  ("15 min - Answer replies FAST (under 10 minutes when possible - speed wins deals) and update Status.", "15 دقيقة - جاوب عالردود بسرعة (أقل من 10 دقايق إذا فيك - السرعة بتربّح الصفقات) وحدّث الـStatus."),
  ("15 min - Post 1 before/after on your own Instagram (your portfolio is your best salesperson).", "15 دقيقة - انشر قبل/بعد واحد على صفحتك (معرض أعمالك هو أفضل بائع عندك)."),
 ]),
 ("4. ANTI-BAN RULES / قواعد ما ينحظر رقمك", [
  ("Use the WhatsApp Business app on a number you intend to keep. Complete the business profile (photo, description) BEFORE sending anything.", "استعمل تطبيق WhatsApp Business على رقم بدك تضل فيه. كمّل بروفايل البزنس (صورة، وصف) قبل ما تبعت أي شي."),
  ("Ramp up slowly: ~10/day in week 1, ~20/day week 2, max ~35/day after. These are cautious practice numbers, not official limits - WhatsApp does not publish them.", "ابدأ بالتدريج: حوالي 10 باليوم أول أسبوع، 20 بالأسبوع التاني، وبعدين 35 كحد أقصى. هي أرقام حذر مش حدود رسمية - واتساب ما بينشرها."),
  ("Never paste the identical text 50 times. The sheet personalises name, handle and problem - also change the greeting now and then.", "ما تنسخ نفس النص 50 مرة. الملف بيخصّص الاسم والهاندل والمشكلة - وغيّر التحية من وقت للتاني."),
  ("No links, PDFs or prices in the first message. A short question gets replies; a brochure gets reports.", "بلا لينكات أو PDF أو أسعار بأول رسالة. سؤال قصير بيجيب ردود، بروشور بيجيب بلاغات."),
  ("If you get 2-3 blocks/reports in one day: pause 48 hours and soften the message. Never use bulk-sender tools or auto-senders.", "إذا إجاك 2-3 حظر/بلاغ بيوم واحد: وقف 48 ساعة وخفّف الرسالة. لا تستعمل أبداً أدوات إرسال جماعي."),
  ("Instagram DMs: keep to ~20-25 new conversations a day on a young account, with a complete profile (photo, bio, real posts).", "DM إنستغرام: حوالي 20-25 محادثة جديدة باليوم على حساب جديد، وبروفايل كامل (صورة، بايو، بوستات حقيقية)."),
 ]),
 ("5. LEGAL / ETHICS / القانون والأخلاق", [
  ("Contact businesses only, using contact details they show publicly. Identify yourself, keep it short, and always include an opt-out line (already in the scripts). If they say stop - mark 'Do Not Contact' and never message again.", "تواصل مع البزنسات بس وبالأرقام اللي هنّي عارضينها علناً. عرّف عن حالك، خليك قصير، وحط دايماً جملة الانسحاب (موجودة بالنصوص). إذا قالوا وقف ← 'Do Not Contact' وما تبعتلن أبداً."),
  ("Rules on unsolicited messages and personal data differ by country (e.g. Saudi Arabia and others have data-protection rules). Do not buy or resell contact lists, and do not store more personal data than you need. If you scale up, check the rules of each country.", "قوانين الرسائل غير المطلوبة وحماية البيانات بتختلف بكل بلد (مثلاً السعودية وغيرها عندها قوانين). لا تشتري ولا تبيع لوائح أرقام، وما تخزّن بيانات شخصية أكتر من اللازم. إذا كبّرت الشغل راجع قوانين كل بلد."),
 ]),
 ("6. GETTING PAID / قبض المصاري", [
  ("Always 50% upfront; deliver a watermarked preview first, final files after the balance. Never start before the deposit.", "دايماً 50% مقدّم؛ بتسلّم معاينة بعلامة مائية أول شي، والملفات النهائية بعد الباقي. ما تبلّش قبل المقدّم."),
  ("Lebanon: cash USD, Whish Money, OMT. Gulf: bank transfer (IBAN), STC Pay (KSA). Iraq: Zain Cash / bank. Egypt: InstaPay, Vodafone Cash. Check fees and limits on YOUR account before quoting - they change.", "لبنان: كاش دولار، Whish Money، OMT. الخليج: تحويل بنكي (IBAN)، STC Pay (السعودية). العراق: Zain Cash / بنك. مصر: InstaPay، Vodafone Cash. تأكد من الرسوم والحدود على حسابك قبل ما تعطي سعر - بيتغيّروا."),
 ]),
 ("6B. PRICING RULES / قواعد التسعير", [
  ("Floor = $5. Never go below: payment fees and your time turn it into a loss. Fiverr's own help centre also lets packages start at $5.", "الحد الأدنى 5$. ما تنزل تحتو: العمولة ووقتك بيحوّلوها لخسارة. حتى Fiverr بتخلي الباقات تبلّش من 5$."),
  ("Prepay: orders up to $15 = 100% upfront. Above $15 = 50% upfront, 50% on delivery. Preview with watermark until paid.", "الدفع: الطلبات لحد 15$ = دفع كامل مقدّماً. فوق 15$ = 50% مقدّم و50% عند التسليم. معاينة بعلامة مائية لحد الدفع."),
  ("Target mix: ~60% micro jobs ($3-$15), ~30% packages ($15-$50), ~10% monthly plans ($45-$90). Monthly plans are the real income.", "الخلطة المطلوبة: حوالي 60% شغلات صغيرة (3-15$)، 30% باقات (15-50$)، 10% اشتراكات شهرية (45-90$). الاشتراكات هنّي الدخل الحقيقي."),
  ("Track $/hour in the Orders sheet. Rule: any service that stays under ~$10/hour after 10 orders = fix the template, raise the price, or kill it. (Marketplace listings show beginner social-media freelancers in Lebanon quoting $15-25/hour - unverified, check yourself.)", "تتبّع $/ساعة بصفحة Orders. القاعدة: أي خدمة بتضل تحت 10$/ساعة بعد 10 طلبات = حسّن القالب أو ارفع السعر أو ألغيها. (إعلانات المنصات بتظهر مستقلين مبتدئين بلبنان بيطلبوا 15-25$/ساعة - مش مؤكد، تحقق بنفسك.)"),
  ("Package discount 15-40% vs buying separately. Never discount micro items.", "خصم الباقات 15-40% مقابل الشراء المنفصل. ما تخفّض سعر الشغلات الصغيرة."),
  ("Speed = profit: build templates once (10 post templates, 3 highlight sets, price-list + catalog layouts) so a $5 job takes ~15 minutes.", "السرعة = ربح: ابني قوالب مرة وحدة (10 قوالب بوستات، 3 مجموعات هايلايت، قوالب لائحة أسعار وكاتالوج) لتصير شغلة 5$ بحوالي 15 دقيقة."),
 ]),
 ("6C. AD COPY / نص الإعلان (do not promise sales or followers)", [
  ("Instagram & business setup - starting $5. Bio, highlights, profile photo, WhatsApp Business, logo, price list & catalog. Delivered in 24-48 hours. DM 'START'.", "تظبيط صفحات إنستغرام وتجهيز البزنس - ابتداءً من 5$. بايو، هايلايت، صورة بروفايل، واتساب بزنس، لوغو، لائحة أسعار وكاتالوج. تسليم خلال 24-48 ساعة. ابعتلنا 'START' 👇"),
  ("Put the full detailed menu in a highlight called 'Prices' and in the catalogue PDF; keep the post itself short: 'starting $5'.", "حط القائمة المفصّلة كاملة بهايلايت اسمها 'Prices' وبالكاتالوج PDF؛ وخلي البوست قصير: 'ابتداءً من 5$'."),
  ("Proof beats promises: attach one real before/after to every ad.", "الإثبات أقوى من الوعود: حط قبل/بعد حقيقي مع كل إعلان."),
 ]),
 ("7. MISTAKES TO AVOID / أخطاء لازم تتجنبها", [
  ("Sending the PDF/catalogue in the first message. (Send it only after a 'yes'.)", "ابعت الكاتالوج بأول رسالة. (بس بعد 'أكيد'.)"),
  ("Pitching 5 services at once. Pitch ONE: the biggest visible problem on THEIR page.", "عرض 5 خدمات مرة وحدة. اعرض خدمة وحدة: أكبر مشكلة ظاهرة بصفحتهم."),
  ("Talking about yourself. Talk about their page and their customers.", "الحكي عن حالك. احكي عن صفحتهم وزباينهم."),
  ("Slow replies or ghosting after 'how much?'. Reply in minutes, always answer a price with a question.", "بطء بالرد أو اختفاء بعد 'كم السعر؟'. جاوب خلال دقايق، ودايماً أي سعر بيجي معه سؤال."),
  ("Going below $5, or doing $5 jobs without a fixed scope. The $5 menu is a HOOK, not the business: ONE deliverable, 1 revision, max 20 minutes, paid upfront, then the upsell (script 14).", "تنزل تحت 5$، أو تعمل شغلة 5$ بلا حدود واضحة. قائمة 5$ هي طُعم مش البزنس: شغلة وحدة، تعديل واحد، 20 دقيقة بالكتير، دفع مقدّم، وبعدها عرض الباقة (نص 14)."),
  ("Starting work before the deposit.", "تبلّش شغل قبل المقدّم."),
  ("Putting Gaza first because 'the market is big'. Connectivity, electricity and payment channels make conversion very low - treat it as low priority (it is last in the Hunt Plan).", "تحط غزة أول شي لأنو 'السوق كبير'. الإنترنت والكهربا وقنوات الدفع بتخلّي التحويل ضعيف جداً - خلّيها أولوية منخفضة (هي آخر شي بالـHunt Plan)."),
  ("Counting 'seen' as interest. Only a reply counts.", "تحسب 'شاف الرسالة' كاهتمام. بس الرد بيحسب."),
 ]),
 ("8. EXTRA REACH PATHS (better than only cold DMs) / طرق وصول إضافية", [
  ("Referrals: every happy client gets the referral script (10% off). Cheapest leads you will ever get.", "الترشيحات: كل زبون مبسوط بياخد نص الترشيح (خصم 10%). أرخص ليدز رح تحصل عليها."),
  ("Your own Instagram as a portfolio: 1 before/after a day (samples or real work with permission). Cold leads check your page before replying.", "صفحتك كمعرض أعمال: قبل/بعد كل يوم (نماذج أو شغل حقيقي بإذن). الليدز بيفتحوا صفحتك قبل ما يردّوا."),
  ("Walk-in (Lebanon): visit nearby shops with their page open on your phone and 2 suggestions. Worth testing - usually gets a stronger response than a DM.", "زيارة مباشرة (لبنان): زور المحلات القريبة وصفحتهم مفتوحة عالتلفون مع اقتراحين. بتستاهل تجرّبها - غالباً الرد أقوى من الـDM."),
  ("Partners who meet shop owners daily: photographers, printing shops, web developers, accountants. Offer 15-20% commission per client.", "شركاء بيقابلوا أصحاب المحلات يومياً: مصورين، مطابع، مطورين مواقع، محاسبين. عرض عمولة 15-20% عن كل زبون."),
  ("Arabic freelance marketplaces (Khamsat, Mostaql) and Fiverr: inbound Gulf/Arab clients. Check each platform's fees and rules first.", "منصات العمل الحر العربية (خمسات، مستقل) و Fiverr: زباين من الخليج والعالم العربي بيجوك هني. تأكد من الرسوم والقوانين أول."),
  ("Local Facebook groups / WhatsApp communities of small businesses: give free tips, answer questions, never spam. People DM you when you are useful.", "غروبات فيسبوك / مجتمعات واتساب لأصحاب المحلات: عطي نصائح مجانية وجاوب أسئلة، بلا سبام. الناس بتكتبلك لما تكون مفيد."),
  ("Monthly plan: after the one-time fix, sell 'Monthly Growth' - this is what turns 50 clients into stable income.", "الاشتراك الشهري: بعد التظبيط لمرة وحدة، بيع 'Monthly Growth' - هيدا اللي بيحوّل 50 زبون لدخل ثابت."),
 ]),
]


# ===== SERVICE MENU (shared by Excel + PDF). (id, category EN, category AR, EN, AR, limits, price, minutes, delivery, tier)
MENU = [
 ("M01","Setup","التجهيز","Username suggestions (10)","اقتراح يوزرنيم (10 خيارات)","10 options, checked for IG / FB / TikTok",3,10,"Same day","Entry"),
 ("M02","Setup","التجهيز","Instagram bio makeover","تظبيط البايو","Bio up to 150 chars + call-to-action, AR or EN",5,15,"Same day","Entry"),
 ("M03","Setup","التجهيز","Profile photo design","تصميم صورة البروفايل","Logo/photo in a branded circle, 2 versions",5,20,"24h","Entry"),
 ("M04","Setup","التجهيز","Instagram page setup","تجهيز صفحة إنستغرام","Business account, category, contact buttons, link, settings",10,40,"24h","Core"),
 ("M05","Setup","التجهيز","Facebook page setup","تجهيز صفحة فيسبوك","Page, cover, about, hours, button, linked to Instagram",10,40,"24h","Core"),
 ("M06","Setup","التجهيز","WhatsApp Business setup","تجهيز واتساب بزنس","Profile, hours, greeting, away message, 5 quick replies",10,40,"24h","Core"),
 ("M07","Setup","التجهيز","Link-in-bio page","صفحة روابط (Link in bio)","One page: WhatsApp, map, menu, Instagram",8,30,"24h","Core"),
 ("M08","Setup","التجهيز","Google Maps listing setup","تسجيل المحل على خرائط غوغل","Profile, category, hours, photos (verification done by client)",12,45,"48h","Core"),
 ("M09","Brand","الهوية","5 highlight covers","5 أيقونات هايلايت","5 covers + names + order, PNG files",5,25,"24h","Entry"),
 ("M10","Brand","الهوية","Simple logo","لوغو بسيط","2 concepts, 1 revision, PNG + PDF",15,60,"48h","Core"),
 ("M11","Brand","الهوية","Brand colors & fonts","ألوان وخطوط الهوية","Palette + 2 fonts + 1-page guide",10,40,"24h","Core"),
 ("M12","Content","المحتوى","1 post design","تصميم بوست","1 feed post, 1 revision",5,15,"24h","Entry"),
 ("M13","Content","المحتوى","3 story designs","3 تصاميم ستوري","3 stories 9:16, 1 revision",5,20,"24h","Entry"),
 ("M14","Content","المحتوى","5 captions","5 كابشنز","5 captions AR/EN + hashtags",5,20,"24h","Entry"),
 ("M15","Content","المحتوى","Business launch post","بوست إطلاق المشروع","Post + caption + story version",5,20,"24h","Entry"),
 ("M16","Content","المحتوى","1-week content ideas","أفكار محتوى لأسبوع","7 post ideas with caption hints",10,35,"24h","Core"),
 ("M17","Content","المحتوى","8-post template pack","باقة 8 بوستات","8 branded posts (offer, product, review...)",30,120,"3 days","Core"),
 ("M18","Content","المحتوى","30-day content plan","خطة محتوى 30 يوم","30 ideas + captions + hashtags + best times",25,120,"3 days","Core"),
 ("M19","Content","المحتوى","Reel edit (1 reel, up to 30s)","مونتاج ريل واحد","From client clips: hook, subtitles, music",12,45,"48h","Core"),
 ("M20","Content","المحتوى","Promo / offer design","تصميم عرض","1 offer post + 1 story",5,15,"24h","Entry"),
 ("M21","Commerce","المنتجات","Price list design","تصميم لائحة أسعار","1 page, up to 20 items",10,40,"24h","Core"),
 ("M22","Commerce","المنتجات","Mini catalog (up to 10 products)","كاتالوج صغير (لحد 10 منتجات)","PDF, client supplies photos",15,60,"48h","Core"),
 ("M23","Commerce","المنتجات","Full catalog (up to 30 products)","كاتالوج كامل (لحد 30 منتج)","PDF, client supplies photos",30,150,"3 days","Premium"),
 ("M24","Commerce","المنتجات","Digital menu (PDF + QR)","منيو رقمي (PDF + QR)","Up to 40 items + QR code",15,60,"48h","Core"),
 ("M25","Commerce","المنتجات","WhatsApp catalog upload (10 products)","رفع 10 منتجات على كاتالوج واتساب","Photos + names + prices, client supplies photos",10,40,"24h","Core"),
 ("M26","Print","المطبوعات","Business card design","تصميم كرت بزنس","Front + back, print-ready PDF",8,35,"24h","Core"),
 ("M27","Print","المطبوعات","Flyer / poster","تصميم فلاير / بوستر","A4 or A5, 1 revision",8,35,"24h","Core"),
 ("M28","Growth","النمو","Written page audit","تقييم مكتوب للصفحة","1-page PDF: 5 issues + how to fix",5,25,"24h","Entry"),
 ("M29","Growth","النمو","Hashtag set (30 tags)","مجموعة هاشتاغات (30)","Local + niche tags",3,10,"Same day","Entry"),
 ("M30","Growth","النمو","10 quick replies","10 ردود جاهزة","WhatsApp / Instagram replies, AR/EN",5,20,"24h","Entry"),
 ("M31","Growth","النمو","Strategy call (30 min)","جلسة استشارة 30 دقيقة","WhatsApp call + written notes",10,40,"48h","Core"),
]
# (id, EN, AR, what EN, what AR, [menu ids], extra minutes, price, billing)
PACKAGES = [
 ("P1","Quick Fix","تصليح سريع","Pick ONE: bio makeover / 5 highlights / profile photo / 1 post / 3 stories / 5 captions","اختار شغلة وحدة: بايو / 5 هايلايت / صورة بروفايل / بوست / 3 ستوري / 5 كابشنز",["M02"],0,5,"One-time"),
 ("P2","Start Me Up","ابدأ معنا","Bio + profile photo + 5 highlight covers + username ideas","بايو + صورة بروفايل + 5 هايلايت + اقتراح يوزرنيم",["M01","M02","M03","M09"],0,15,"One-time"),
 ("P3","Ready to Launch","جاهز للإطلاق","Instagram setup + bio + photo + 5 highlights + WhatsApp Business + launch post","تجهيز إنستغرام + بايو + صورة + 5 هايلايت + واتساب بزنس + بوست إطلاق",["M04","M02","M03","M09","M06","M15"],0,30,"One-time"),
 ("P4","Business from Zero","بزنس من الصفر","Instagram + Facebook + WhatsApp Business setup, bio, photo, highlights, simple logo, launch post","تجهيز إنستغرام + فيسبوك + واتساب بزنس، بايو، صورة، هايلايت، لوغو بسيط، بوست إطلاق",["M04","M05","M06","M02","M03","M09","M10","M15"],0,50,"One-time"),
 ("P5","Monthly Care","العناية الشهرية","Every month: 8 branded posts + 5 captions + 3 stories + short report","كل شهر: 8 بوستات + 5 كابشنز + 3 ستوري + تقرير قصير",["M17","M14","M13"],30,45,"Monthly"),
 ("P6","Monthly Pro","الشهرية برو","Every month: 16 posts + 4 reels + strategy call + report","كل شهر: 16 بوست + 4 ريلز + جلسة استشارة + تقرير",["M17","M17","M19","M19","M19","M19","M31"],30,90,"Monthly"),
]
def pkg_stats(pk):
    pr = {m[0]:m for m in MENU}
    value = sum(pr[i][6] for i in pk[5]); mins = sum(pr[i][7] for i in pk[5]) + pk[6]
    return value, mins
