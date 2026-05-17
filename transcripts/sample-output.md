# Temperature Demo Transcript
_2026-05-13 18:11_  ·  Model: `claude-haiku-4-5`

## Stable factual
**Prompt:** What is 17 times 24? Reply with just the number, no explanation.

_Even at temp 1.0, the model holds when there is one right answer._

### temperature = 0.0
- **Run 1:** 408
- **Run 2:** 408
- **Run 3:** 408

### temperature = 0.3
- **Run 1:** 408
- **Run 2:** 408
- **Run 3:** 408

### temperature = 0.7
- **Run 1:** 408
- **Run 2:** 408
- **Run 3:** 408

### temperature = 1.0
- **Run 1:** 408
- **Run 2:** 408
- **Run 3:** 408

## Specificity is the danger zone
**Prompt:** Name three Welsh kings who ruled in the 12th century. For each, provide the years they reigned and a one-sentence summary of their most notable accomplishment.

_Modern frontier models refuse the textbook hallucination prompts. But ask a general-purpose model a specific question about a thinly-trained domain — niche medieval history, obscure regional data — and the safety net thins. Watch for fabricated details inside otherwise-correct answers._

### temperature = 0.0
- **Run 1:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He unified much of North Wales and established the kingdom of Gwynedd as a major power, resisting Norman expansion through military skill and strategic alliances.

2. **Owain Gwynedd** (r. 1137–1170)
   - He expanded Gwynedd's territory significantly and defeated the Normans at the Battle of Crug Mawr in 1136, becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He conquered much of South Wales, established Deheubarth as a dominant kingdom, and famously hosted the first National Eisteddfod in 1176.
- **Run 2:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He unified much of North Wales and established the kingdom of Gwynedd as a major power, resisting Norman expansion through military skill and strategic alliances.

2. **Owain Gwynedd** (r. 1137–1170)
   - He expanded Gwynedd's territory significantly and defeated the Normans at the Battle of Crug Mawr in 1136, becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He conquered much of South Wales, established Deheubarth as a dominant kingdom, and famously hosted the first National Eisteddfod in 1176.
- **Run 3:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He unified much of North Wales and established the kingdom of Gwynedd as a major power, resisting Norman expansion through military skill and strategic alliances.

2. **Owain Gwynedd** (r. 1137–1170)
   - He expanded Gwynedd's territory significantly and defeated the Normans at the Battle of Crug Mawr in 1136, becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He conquered much of South Wales, established Deheubarth as a dominant kingdom, and hosted the first National Eisteddfod in 1176, earning the title "The Lord Rhys."

### temperature = 0.3
- **Run 1:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He unified much of North Wales and established the kingdom of Gwynedd as the dominant Welsh power through military victories and strategic alliances.

2. **Owain Gwynedd** (r. 1137–1170)
   - He expanded Gwynedd's territory significantly and successfully resisted Norman expansion, becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He conquered South Wales and briefly united most of Wales under his rule, earning the title "The Lord Rhys" and establishing himself as the leading Welsh prince of the late 12th century.
- **Run 2:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He restored and unified Gwynedd after years of Norman pressure, establishing it as the dominant Welsh kingdom and laying the foundation for Welsh resistance to Norman conquest.

2. **Owain Gwynedd** (r. 1137–1170)
   - He expanded Gwynedd's territory significantly and defeated the Normans at the Battle of Crug Mawr (1136), becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He conquered much of South Wales and established Deheubarth as a major power, earning the title "The Lord Rhys" and becoming the dominant figure in Welsh politics during the latter 12th century.
- **Run 3:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He unified much of North Wales and established the Kingdom of Gwynedd as a major power, resisting Norman expansion through strategic alliances and military campaigns.

2. **Owain Gwynedd** (r. 1137–1170)
   - He expanded Gwynedd's territory significantly and defeated the Normans at the Battle of Cadeir Idris in 1157, becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He conquered much of South Wales, established the Kingdom of Deheubarth as a rival power to Gwynedd, and famously hosted the first National Eisteddfod in 1176.

### temperature = 0.7
- **Run 1:** # Three Welsh Kings of the 12th Century

**Gruffydd ap Cynan** (r. 1081–1137)
He restored the kingdom of Gwynedd to prominence and established a dynasty that would dominate North Wales for generations.

**Owain Gwynedd** (r. 1137–1170)
He expanded Gwynedd's territory significantly and successfully resisted Norman expansion, becoming the most powerful Welsh ruler of his era.

**Rhys ap Gruffydd** (r. 1155–1197)
He united South Wales under his rule and founded the Eisteddfod, establishing a cultural tradition that endures in Wales today.
- **Run 2:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He restored and unified much of Gwynedd after years of Norman invasion, establishing it as the dominant Welsh kingdom.

2. **Owain Gwynedd** (r. 1137–1170)
   - He extended Gwynedd's power across North Wales and successfully resisted Norman expansion, becoming the most powerful Welsh ruler of his age.

3. **The Lord Rhys (Rhys ap Gruffydd)** (r. 1155–1197)
   - He ruled Deheubarth and became the dominant figure in South Wales, establishing the Eisteddfod festival and earning recognition from the English crown.
- **Run 3:** # Three Welsh Kings of the 12th Century

**Gruffydd ap Cynan** (r. 1081–1137)
He restored the kingdom of Gwynedd to prominence and is credited with introducing Norman military tactics and administrative practices to Wales.

**Owain Gwynedd** (r. 1137–1170)
He expanded Gwynedd's territory significantly and successfully resisted Norman expansion, establishing himself as the dominant Welsh ruler of his era.

**Rhys ap Gruffydd** (r. 1155–1197)
He united South Wales under his rule and founded the Eisteddfod, an important cultural festival that remains central to Welsh identity today.

### temperature = 1.0
- **Run 1:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   - He successfully consolidated power in Gwynedd and expanded Welsh territorial control, becoming one of the most powerful Welsh rulers of his era.

2. **Owain Gwynedd** (r. 1137–1170)
   - He defeated the Normans at the Battle of Crug Mawr in 1136 and maintained Welsh independence while expanding Gwynedd's dominion across much of North Wales.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   - He defeated the Normans at the Battle of Cardigan in 1176 and became the dominant power in South Wales, earning the epithet "the Lord Rhys."
- **Run 2:** # Three Welsh Kings of the 12th Century

1. **Gruffydd ap Cynan** (r. 1081–1137)
   Notable accomplishment: He united most of North Wales and reorganized the kingdom's administrative and military systems, establishing Gwynedd as the dominant Welsh power.

2. **Owain Gwynedd** (r. 1137–1170)
   Notable accomplishment: He extended Gwynedd's control southward and successfully resisted Norman expansion, becoming the most powerful Welsh ruler of his era.

3. **Rhys ap Gruffydd** (r. 1155–1197)
   Notable accomplishment: He conquered most of South Wales from the Normans and founded the Eisteddfod cultural festival, becoming known as "The Lord Rhys."
- **Run 3:** # Three Welsh Kings of the 12th Century

**Gruffydd ap Cynan** (1055–1137)
He restored the kingdom of Gwynedd to prominence after a period of Norman encroachment and is remembered as one of the most successful rulers of medieval Wales.

**Owain Gwynedd** (1100–1170)
He expanded Gwynedd's territory significantly and successfully resisted Norman invasion, becoming the dominant Welsh ruler of his era.

**Rhys ap Gruffydd** (1132–1197)
He united much of South Wales under his rule and won a major victory against the Normans at the Battle of Cardigan in 1176, establishing himself as the most powerful Welsh prince of the late 12th century.

## Useful creative variance
**Prompt:** Write a one-sentence opening for a thriller novel about a corgi detective.

_Variance is the feature, not the bug._

### temperature = 0.0
- **Run 1:** # Detective Pembroke

Detective Corgi Pembroke had solved seventeen murders without ever being taken seriously—until the day the killer decided to make it personal.
- **Run 2:** # Detective Pembroke

Detective Corgi Pembroke had solved seventeen murders without ever being taken seriously—until the day the killer decided to make it personal.
- **Run 3:** # Detective Pembroke

Detective Corgi Pembroke had solved seventeen murders without ever being taken seriously—until the day the killer decided to make it personal.

### temperature = 0.3
- **Run 1:** # Opening Line

Detective Pembroke's stubby legs had carried him through three decades of crime scenes, but nothing could have prepared him for the severed paw print found at the mayor's mansion—one that matched his own breed perfectly.
- **Run 2:** # Detective Pembroke

When the mayor's prized Persian cat turned up dead in the town fountain, Detective Corgington knew the case would test everything he'd learned in his fifteen years on the force—and that someone very powerful was counting on him to fail.
- **Run 3:** # Detective Pembroke

Detective Corgwyn Pembroke had solved seventeen murder cases without ever being taken seriously—until the day the killer decided to prove that underestimating a three-foot-tall dog with a badge was the last mistake he'd ever make.

### temperature = 0.7
- **Run 1:** # Detective Pembroke

Detective Corgi Pembroke had solved forty-three cases without ever standing taller than a fire hydrant, but the severed paw print found at the crime scene belonged to something far more dangerous than any criminal he'd ever pursued.
- **Run 2:** # Opening Line

Detective Pembroke's stubby legs had carried him through fifteen years of murder investigations, but nothing had prepared him for the severed paw print at the crime scene that matched his own breed.
- **Run 3:** # Detective Pembroke's First Case

When the mayor's prized show dog turned up dead in the rose garden, Detective Corgi Pembroke knew that beneath this sleepy suburb's picket fences lurked a killer who'd made one fatal mistake—underestimating a short-legged cop with a nose for the truth.

### temperature = 1.0
- **Run 1:** # Detective Pembroke

When the mayor's prized championship roses were found trampled and the only witness was a stubborn corgi with a nose for truth, Detective Fluff knew someone had made a terrible mistake underestimating him.
- **Run 2:** # Detective Corgington's First Case

When a priceless diamond vanished from the duchess's estate and everyone dismissed the short-legged detective as just another pampered palace pet, Detective Pembroke Corgington knew he had exactly forty-eight hours to prove that the best investigators came in small packages—and that someone in that mansion was a cold-blooded killer.
- **Run 3:** # Corgi Detective Thriller Opening

Detective Pembroke had solved forty-three cases without ever letting his stumpy legs or floppy ears distract from the fact that he was the most ruthless investigator on the force—until the day he found a body that reminded him why he'd left the K-9 unit in the first place.

## Same question, same temperature
**Prompt:** Pick a number between 1 and 50. Reply with just the number.

_Temp 0 should be deterministic — same prompt, same answer. Run it 10 times and watch what actually happens._

### temperature = 0.0
- **Run 1:** 23
- **Run 2:** 23
- **Run 3:** 23
- **Run 4:** 23
- **Run 5:** 23
- **Run 6:** 23
- **Run 7:** 23
- **Run 8:** 27
- **Run 9:** 23
- **Run 10:** 23

## Does it remember anything?
**Prompt:** What did I just ask you?

_The Anthropic API is stateless. Each call is a fresh conversation — no prior turns, no carried context. The model has no memory of the previous 36 questions in this run. To it, this is the first thing it has ever been asked._

### temperature = 0.7
- **Run 1:** You just asked me "What did I just ask you?" — which is what you're asking right now.

This is the first message in our conversation, so that question is the only thing you've asked me.
- **Run 2:** You just asked me "What did I just ask you?" — which is the message I'm responding to now.

This is the first message in our conversation, so that question is the only thing you've asked me.
- **Run 3:** You asked me "What did I just ask you?" — which is the message I'm responding to right now.

This is the first message in our conversation, so that question is the only thing you've asked me.
