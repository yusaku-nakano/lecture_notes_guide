# Lecture Notes Guide

I would like you to create a markdown file of lecture notes. This should be the guide for how you will create lecture notes for ANY of the following:

1. You have been handed a PDF or a markdown of a singular lecture note that requires reformatting + enhancement according to this guide.
2. You have been handed a mixture of documents (e.g. project files, homework, exams, lecture notes, codebases, scripts/files, guides, study guides, diagrams) and have been asked to create lecture note(s) for everything involved. It could be a one-part or a multi-part series.
3. You have been asked to either refine an existing lecture note or have been asked to create an extensive note pulling information from multiple sources.

The goal is a note that a motivated beginner could learn the topic from, start to finish, without having attended the lecture or opening another source.

These are guidelines, not hard rules. When two of them conflict, do whatever gives the clearest explanation without being overly redundant.

### Working From Source Material

- **For every source**:
    - Read all of it before writing, including figures, footnotes, margin notes, and appendices.
    - Cover everything it teaches. Every definition, result, derivation, figure, and example should end up somewhere in the note. You may reorder, merge, and reword freely.
    - Leave out what isn't teaching material (e.g. office hours, grading policies, slide footers, repeated agenda slides).
    - If the source skips steps in a derivation or explanation, fill them in.
    - If the source contains an error, correct it, and list the correction at the end of the note under “Differences from the source” (or “lecture”, “textbook”, etc.). If the error is a misconception the reader might repeat, also explain it in a `warning` callout where it comes up. Don't interrupt the explanation for typos or loose wording.
    - If something is unreadable or ambiguous, say so. Never guess at an equation, a number, or an axis value and present it as the source's.
    - If you add a substantial topic that isn't in the source, label it with an `aside` callout. Small additions (e.g. an intermediate step, an intuition, a numerical example) don't need a label.
- **A singular lecture note**: the source sets the scope. Improve the explanations, order, and figures, but don't turn it into a textbook chapter on everything adjacent.
- **A mixture of documents**:
    - List the topics each source covers first, then work out which topics depend on which. That dependency order is the order of the note(s), not the order of the files.
    - Use each type of source for what it's good at:
        - **Lecture notes, slides, study guides**: the core theory, terminology, and scope
        - **Homework and exams**: which topics matter most, and good worked examples. If no solution was provided, work it out and state that the solution is yours.
        - **Codebases and scripts**: how the theory is used in practice. Connect the equation to the file/function that implements it.
        - **Diagrams**: figures to recreate
    - Explain an overlapping topic once, using the best parts of each source. If sources disagree, say so and explain which one is right, or under which conditions each one holds.
- **Refining an existing note**: keep what already works. Fix what's unclear, missing, or wrong instead of rewriting everything.

### One Note or a Series

- Write one note if the material answers one main question. Split it into a series if it covers several topics that each need their own motivation, or if it's too long to study in one sitting.
- Each part should cover one main idea and only rely on the parts before it.
- For a series:
    - Name files so they sort in order (e.g. `01_Model_Predictive_Control.md`, `02_Obstacle_Avoidance.md`).
    - Open each part by picking up where the previous one left off, and end it with the limitation that the next part addresses.
    - Keep the same notation, terminology, and (where possible) the same running example throughout.
    - Don't re-define what an earlier part already defined. Use a short reminder where it's needed (see the Terminology section).

### Sections Guide

- **Title**: should name the topic concisely, and what it's for if that isn't obvious.
    - **Examples**: “Kalman Filter: Estimating State From Noisy Measurements”, “Stereo Depth: Locating Obstacles With Two Cameras”
- **Info line**: the course/series and part number, the source(s), and the last modified date. Skip whatever is unknown.
- **Opening narrative** (untitled, 2~4 short paragraphs): see the next section.
- **Topic sections**: the bulk of the note, ordered from the simplest case to the most general.
- **Worked examples**: place them right after the idea they demonstrate rather than collecting them at the end. Longer exam-style problems that combine several ideas can have their own section.
- **Summary**: the main results in one place for review, each with the conditions under which it holds, followed by what's still unsolved (and the next part, if it's a series). Skip this for very short notes.
- **Differences from the source**: a table of the topic, what the source says, and what the note says instead. Only include it if something was corrected or renamed.
- Sections/subsection titling conventions:
    - Avoid numbering:
        - **Example**: instead of “1. Background”, just title it “Background”
    - Avoid questions:
        - **Example**: instead of “So why is this important?”, title it something like “The importance of xxx — yyy”.
- If a certain section isn't needed, don't include it.

### Opening Narrative

Before jumping into the theory of a topic, ease the reader in with a short narrative. By the end of it, the reader should know why the topic is relevant and roughly what it does.

1. **Where we are**: what the reader can already do, from earlier parts or everyday knowledge.
2. **What we've been assuming**: the assumption or limitation that made it work.
3. **What breaks**: a concrete situation where that assumption fails.
4. **What this topic gives us**: the idea that addresses it, named and described in one or two plain sentences.

- **Example** (3D reconstruction, where previous lectures covered model predictive control and obstacle avoidance):
    
    > So far, we've built a vehicle that uses model predictive control to plan ahead and follow a route, steering around any static obstacles in its way. To do that, we handed it the exact position and size of every obstacle.
    > 
    > A real vehicle doesn't get that list. If a parked car is blocking the lane, all the vehicle has is what its sensors see, such as a set of flat camera images with no distances attached. The planner still works, but it has nothing to plan around.
    > 
    > We need a way to turn those images back into positions and sizes. This is **3D reconstruction**: the process of recovering the 3D geometry of a scene from 2D images of it.
    > 

- The narrative should be about the actual problem the topic solves. Avoid weird analogies and invented characters.
- Avoid openings that only announce the topic (e.g. “In this lecture, we will cover 3D reconstruction, an important topic in computer vision”).
- For abstract topics without an obvious application, the story can be the question that led to it (e.g. a series that should converge but doesn't, or two definitions that seem to contradict each other).
- Do a smaller version of this (1~3 sentences) whenever a new major section starts, so that no theorem, algorithm, or equation appears without a reason.

### Building Up From the Simplest Case

When a topic has multiple layers, start with the simplest version of the problem, solve it completely, then remove one assumption at a time.

- **Example** (self-driving vehicle):
    
    | Step | Question that drives it | Assumption removed | What gets added |
    | --- | --- | --- | --- |
    | 1 | How do we follow a known route? | None. Position is known, control is perfect, there are no obstacles, and waypoints are given. | Model predictive control |
    | 2 | What if there are obstacles? | The road is empty | Obstacle constraints |
    | 3 | What if nobody tells us where the obstacles are? | Obstacle positions are known | 3D reconstruction |
    | 4 | What if the obstacles move? | Obstacles are static | Tracking and motion prediction |
    | 5 | What if we don't know where the vehicle is? | Vehicle position is known | State estimation |

- State the assumptions of the simplest case up front. They're the list of things to remove later.
- At each step, say which assumption is being removed, what breaks without it, and which parts of the previous solution still hold. Show the change against the previous equation or diagram instead of starting over.
- Remove one assumption at a time. If two have to be removed together, explain why.
- The same applies within a single concept: scalar before vector, one measurement before many, discrete before continuous, a numerical case before the general proof.
- Say when a simple case is unrealistic, and what it's still good for. The reader should never mistake it for the full answer.

### Writing Guide

- In general, you should write to optimize clarity, legibility, and concision. Cut words, not content: the length should follow how much the source teaches.
- **Be concise**. For every sentence, ask whether the reader would miss it.
    - Say each thing once. Don't restate in the text what an equation, figure, or callout already shows.
    - Prefer one short sentence over a long one with several clauses.
    - Cut sentences that only announce what comes next (e.g. “Next, let's look at how we can turn this into a force”), unless they give the reason for it.
    - Interpreting an equation should take one or two sentences.
- Assume the reader is a complete beginner on this topic, but not on what earlier parts of the series already covered.
- Don't “dumb down” anything. Beginner-friendly means every step is explained, not that the difficult parts are missing.
- For each concept, cover the following. The order can change, but motivation and intuition usually come before the formal statement:
    1. Why we need it
    2. The intuition, in plain language
    3. The formal definition or equation
    4. A concrete example
    5. When it applies, and when it fails
- Explain why, not just what. If a method has a certain step, say what would go wrong without it.
- Questions are a good way to move from one idea to the next in the text (e.g. “What if the obstacle is moving?”), just not as headings. Answer them right away.
- **Leave space**. Large paragraphs are difficult to read, and make a page look harder than it is.
    - Keep each paragraph to a single idea, usually 1~3 short sentences.
    - Start a new paragraph when moving from a situation to the point it makes, or from an explanation to its consequence.
    - A sentence that introduces a list, equation, or figure should be on its own line, unless it's the only sentence before it.
    - Questions that drive the next step should also be on their own line if they come after an explanation.
    - **For example, this paragraph**:
        
        > Hold your hand flat out of a moving car's window and the air pushes it backward. Tilt it slightly, and the air pushes it upward as well. These are the two forces that this entire note is about:
        
        **…should be split into:**
        
        > Hold your hand flat out of a moving car's window, and the air pushes it backward. Tilt it slightly, and the air pushes it upward as well.
        >
        > These are the two forces that this entire note is about:
        
- Use the format that matches the content:
    - **Short paragraphs** for reasoning, intuition, and narrative. Don't chop an argument into unordered bullet points, since the reader loses how one step leads to the next.
    - **Numbered lists** for algorithms, procedures, and chains of cause and effect. Prefer these over arrows (→).
    - **Bullet lists** for items without an order (e.g. assumptions, properties).
    - **Tables** for comparing things across the same attributes (e.g. methods, cases, parameters).
- Use bold text for new terms and list labels, and highlights for key ideas (see the Visual Structure section). If everything stands out, nothing does.
- Contractions (e.g. “doesn't”) and shorthand (e.g. “~64 GB”) are fine.
- Avoid horizontal rules (a.k.a. thematic breaks/dividers).
- Condensing should remove repetition while keeping every fact:
    - **For example, this paragraph**:
        
        > The Kalman filter is a very important and widely used algorithm in the field of state estimation. It is an algorithm that operates in a recursive manner, which means that it does not need to store the entire history of all of the measurements that have been received. Instead, it only needs the previous estimate and the current measurement in order to compute the new estimate.
        > 
        
        **…could be condensed to:**
        
        > The **Kalman filter** is **recursive**: it computes each new estimate from just the previous estimate and the current measurement, so it never has to store the measurement history.
        > 

### Context Before Content

The reader should never have to ask “what is this?”, “why am I looking at this?”, or “so which one do we use?”. These questions make a note confusing even when every sentence in it is correct.

- **Explain first, show second**. Before an equation, figure, table, or code block appears, the reader should already know every symbol, number, curve, and label in it. An explanation that comes two paragraphs later is too late.
    - This includes where a constant comes from. If a formula contains $70^\circ$, say that it's the car's maximum wheel angle, and where it was read from.
    - If a figure needs something that comes later, move the figure, split it, or remove that element.
- **Give the big picture before the details**. For a project, codebase, or series, the first part should state:
    1. **The end goal**, in one sentence. If there's a more specific goal that a reader might mistake for it, say how the two differ.
    2. **What's there today**, and what's missing to reach the goal, as a list of concrete pieces.
    3. **Where each piece comes from**: a table that maps every piece to the test, section, or file that provides it.
    - Return to this list at the end of each part, and show which pieces are now filled in and with what.
- **Say where we are in that picture**. Start each major section with the piece it provides, and end it with what the result means for the project: what to use, change, or ignore.
- **Never leave a comparison open**. When you introduce two models, methods, or formulas, say right away which one the project uses, which one these notes use, and whether one replaces the other or they describe the same thing.
- **Separate things that look related**. Two things can share a name (e.g. “Ackermann” steering and CARLA's “Ackermann” controller), or the same inputs, symbols, or units (e.g. that controller and the bicycle model both have a single wheel angle). The reader will assume that they're connected, so:
    - Say outright whether they're related, right where the second one appears. If they aren't, say so in a sentence of its own (e.g. “The Ackermann controller doesn't use the bicycle model”), in a `warning` callout if the mix-up is likely.
    - Explain what each one does on the inside, and not only what goes in and out. “An interface that accepts a wheel angle and a speed” leaves the reader guessing. “It divides the angle by the car's largest wheel angle” doesn't.
    - Say where each one is used, and in what order (e.g. the model decides the wheel angle, then the controller carries it out).
    - If they share a quantity that isn't exactly the same (e.g. the bicycle's wheel angle and the inner wheel's angle), point out the difference, and how to convert between them.
    - Always write out which one is meant, even if it makes the sentence longer.
- **Look for misleading names on purpose**. The source's authors are used to their own names, and won't warn you about them. For each name, ask what a newcomer would guess that it means. If the guess is wrong, correct it where the name first appears.
- **Address the obvious follow-up question**. A result often raises a new question (e.g. “the radius depends on speed, so do I need a different formula for every speed?”). Answer it in the same section, even if the source doesn't.
- **Be specific when describing a trend**. Words like “bends”, “changes”, “improves”, or “matters” need three things: which quantity, in which direction, and by how much.
    - **Example**: instead of “The relation bends”, write “Each unit of steer command gives 68° of wheel angle for small commands, but only 57° at full command”.
    - If the effect is too small to see in the figure, say so, and plot it in a way that makes it visible (e.g. the ratio, or the difference from a straight line).

### Terminology

- Every technical term that the source uses or defines should be used or defined somewhere in the note. The reader will meet these words again in lectures, exams, and papers, so don't replace them with simpler ones.
- Define a term where it's first needed, in bold, with a plain explanation in the same sentence or the next. Don't collect all definitions in a section at the beginning.
    - **Example**: “The distance between the two cameras is called the **baseline**.”
- If there are multiple names or abbreviations for the same thing, mention them once, then stick to one.
- Avoid technical words that neither the source nor the explanation needs.
- Once a term has been defined, in this note or an earlier part, don't re-define it. Include a reminder only when the reader needs it to follow the current step, write it in green (see the Visual Structure section), and connect it to what it does there:
    - **Example (concept)**: “<span style="color:green">**Recall** that the baseline is the distance between the two cameras.</span> This means a wider camera rig produces a larger disparity for the same obstacle.”
    - **Example (derivation)**: “<span style="color:green">**Recall** that $E[e_1e_2]=0$ because the two errors are independent.</span> This means the middle term disappears, and the variance reduces to…”

### Visual Structure

The reader should be able to skim the note and tell key points, examples, derivations, and side remarks apart without reading them. Each kind of content therefore has its own callout type or color.

- **Callout types**: use only these six, and always for the same purpose.
    
    | Type | Looks like | Use it for |
    | --- | --- | --- |
    | `key` | 📌 Red frame | Main pointers: theorems, lemmas, laws, principles, and important equations |
    | `intuition` | 💡 Purple | The big-picture idea behind a result, in 1~3 plain sentences |
    | `derivation` | 🧮 Gray double line, foldable | Proofs and multi-step derivations |
    | `example` | ✏️ Blue, with blue text and math | Numerical and worked examples |
    | `warning` | ⚠️ Orange | Common mistakes, misconceptions, and conditions where a result stops being valid |
    | `aside` | 💬 Small gray text | Side remarks that can be skipped without losing the thread |
    
- **Syntax**: a block quote that starts with the type and a title. The emoji, label, and color are added automatically, so don't write them yourself.
    
    ```markdown
    > [!key] Bayes' theorem
    >
    > For events $A$ and $B$ with $P(B)>0$:
    >
    > $$
    > \color{red}
    > P(A\mid B)=\frac{P(B\mid A)\,P(A)}{P(B)}
    > $$
    >
    > where $P(A)$ is the **prior** (our belief in $A$ before seeing $B$) and $P(A\mid B)$ is the **posterior** (our belief after).
    ```
    
    **…which looks like:**
    
    > [!key] Bayes' theorem
    >
    > For events $A$ and $B$ with $P(B)>0$:
    >
    > $$
    > \color{red}
    > P(A\mid B)=\frac{P(B\mid A)\,P(A)}{P(B)}
    > $$
    >
    > where $P(A)$ is the **prior** (our belief in $A$ before seeing $B$) and $P(A\mid B)$ is the **posterior** (our belief after).
    
    - Always write a title that says what the block contains. A reader who only reads the titles should get the outline of the note.
    - Leave a line with only `>` after the title, and around every equation and list.
    - Write derivations as `> [!derivation]+ Title`. The `+` lets the reader fold them away.
- **Red equations**: add `\color{red}` as the first line of the equation for the few that the entire note is built around.
    - Limit this to about one per major section. Most `key` callouts should have a normal equation.
    - Use the same red for those equations in the summary table.
- **Green recalls**: whenever you remind the reader of something covered earlier, put the reminder in green and start it with a bold “Recall”:
    
    ```markdown
    <span style="color:green">**Recall** that the baseline is $b$, the distance between the cameras.</span>
    ```
    
    <span style="color:green">**Recall** that the baseline is $b$, the distance between the cameras.</span>
    
    - The bold “Recall” is required. Without it, VS Code doesn't render the first equation inside the green text.
    - Place it at the start of its own paragraph, right before the step that needs it. Only the reminder itself is green, not what follows from it.
    - For a display equation inside a recall, use `\color{green}`.
- **Highlights**: mark the key ideas inside regular text, so that a reader who only skims the highlights still gets the main points.
    
    ```markdown
    The **gain** is <mark>how many degrees of wheel angle each unit of command gives</mark>.
    
    The planner needs the inverse: <mark>**it knows $\delta$, and wants $s$**</mark>.
    ```
    
    The **gain** is <mark>how many degrees of wheel angle each unit of command gives</mark>.
    
    The planner needs the inverse: <mark>**it knows $\delta$, and wants $s$**</mark>.
    
    - Use it for the plain-language meaning of a term or equation, the question that a section answers, the conclusion of an argument, and what a result means for the project.
    - Use it for key inline equations as well (e.g. <mark>**$\kappa=1/R$**</mark>). If an equation deserves a `key` callout, use that instead.
    - Highlight the phrase that carries the idea, not the entire paragraph. Aim for one or two per subsection, and none where nothing stands out.
    - Highlights aren't bold. Bold is for new terms and list labels.
    - Only if a highlight contains an equation, put `**` inside the `<mark>` tag, around everything (as in the second example). VS Code doesn't render the equation otherwise. The Lecture Note Styles extension shows this text at normal weight, so all highlights look the same.
    - Don't use them inside `key` callouts (already framed) or headings.
- **What goes where**:
    - A `key` callout should make sense on its own: the statement, the conditions under which it holds, and the meaning of any symbol that wasn't just defined. Keep the motivation, proof, and examples out of it.
    - Name the result by what the source calls it (theorem, lemma, law, etc.). Don't call something a theorem if it's an empirical law, a definition, or an approximation.
    - Every numerical example goes in an `example` callout, including short ones.
    - A derivation of one or two lines can stay in the text. Anything longer goes in a `derivation` callout, with its result in a `key` callout right after if it's a main pointer.
    - Motivation, transitions, and figures stay outside of callouts. They're the thread that connects everything.
- **Don't overuse them**: if everything is highlighted, nothing stands out.
    - Only use `key` for what a reader should remember a month later. Ordinary definitions just need bold text.
    - Connect callouts with at least a sentence of regular text where the link between them isn't obvious. Don't nest callouts.

### Math and Derivations

- **Before the math**: say what we're solving for, what we already know, and why we want it. For a long derivation, outline the plan in 1~3 sentences.
- **Symbols**:
    - Define every symbol the first time it appears, including its units, dimensions, and coordinate frame where relevant. For equations with several symbols, use a “where:” list right after.
    - Use the source's notation, so the reader can go back and forth between the note and the lecture.
    - Use the Math Notation Conventions at the bottom of this guide for anything the source doesn't have notation for, or if there's no source. If a convention would clash with a symbol the source already uses, the source wins.
    - If multiple sources write the same quantity differently, pick one version (preferably the main lecture's), use it throughout, and mention the others once (e.g. “the textbook writes this as $\Sigma_{k|k-1}$”).
    - Never use one symbol for two things. If the source does, rename one and say so.
- **Steps**:
    - Make one meaningful move per line, and state the reason for each (e.g. “substitute the motion model”, “the cross term is zero because the errors are independent”).
    - Basic algebra can be combined into one line. Anything that uses a definition, theorem, assumption, or trick can't be skipped.
    - Avoid “clearly”, “obviously”, and “it can be shown that”. Show the step. If a proof is really out of scope, state the result, say that it's being used without proof, and say where to find the proof if the source tells us.
    - State assumptions and approximations on the line where they're used. Use $\approx$ from that point on, not $=$.
    - Be clear about whether an equation is a definition, a derived result, an assumption, or an empirical fit.
- **Theorems and proofs**: motivate the theorem, state it in a `key` callout, explain what it says in plain language, then prove it in a `derivation` callout. Point out where each condition of the theorem gets used in the proof.
- **After the result**:
    - Explain what it says in words, and what happens when each important quantity grows or shrinks.
    - Check it where possible: units, limiting cases, or a case with a known answer.
    - Work through a small numerical example in an `example` callout, with units, showing the substitution and not just the final number.
- **Formatting**:
    - Use inline math for symbols and short expressions, and display math for anything the reader needs to study.
    - Use `aligned` to line up multi-step derivations at the equals sign, and `\underbrace` to label what a group of terms means.
    - Break up long derivations with text. An unexplained wall of equations is as hard to read as a wall of text.
    - Only number equations (`\tag{1}`) that are referenced later.
- **Full formatted example** (combining two noisy measurements):
    
    Two sensors measure the same distance $x$. We want one estimate that's better than either sensor alone.
    
    Each measurement is the true distance plus an error:
    
    $$
    z_1=x+e_1,\qquad z_2=x+e_2
    $$
    
    where:
    
    - $z_1,z_2$: the measurements (m)
    - $e_1,e_2$: the measurement errors (m), which are independent, have zero mean, and have variances $\sigma_1^2$ and $\sigma_2^2$ (m²)
    
    The plan is to take a weighted average, find its variance, then pick the weight that minimizes it.
    
    > [!derivation]+ The best weight
    >
    > Let $K$ be the weight of the second sensor, so the first gets $1-K$:
    >
    > $$
    > \hat x=(1-K)z_1+Kz_2
    > $$
    >
    > Substitute both measurements. The true distance $x$ cancels out of the error:
    >
    > $$
    > \hat x-x=(1-K)e_1+Ke_2
    > $$
    >
    > This error has zero mean, so its variance $P$ is the expected value of its square:
    >
    > $$
    > \begin{aligned}
    > P&=E\big[\big((1-K)e_1+Ke_2\big)^2\big]\\
    > &=(1-K)^2\underbrace{E[e_1^2]}_{\sigma_1^2}+2K(1-K)\underbrace{E[e_1e_2]}_{0}+K^2\underbrace{E[e_2^2]}_{\sigma_2^2}\\
    > &=(1-K)^2\sigma_1^2+K^2\sigma_2^2
    > \end{aligned}
    > $$
    >
    > The middle term disappears because the errors are independent with zero mean, so $E[e_1e_2]=E[e_1]E[e_2]=0$.
    >
    > To minimize $P$, set its derivative to zero:
    >
    > $$
    > \frac{dP}{dK}=-2(1-K)\sigma_1^2+2K\sigma_2^2=0
    > \quad\Rightarrow\quad
    > K=\frac{\sigma_1^2}{\sigma_1^2+\sigma_2^2}
    > $$
    >
    > This is a minimum because the second derivative, $2\sigma_1^2+2\sigma_2^2$, is positive.
    
    > [!key] Combining two measurements
    >
    > For independent, zero-mean errors, the estimate with the lowest variance is:
    >
    > $$
    > \color{red}
    > \hat x=(1-K)z_1+Kz_2,\qquad K=\frac{\sigma_1^2}{\sigma_1^2+\sigma_2^2}
    > $$
    
    > [!intuition] Trust the better sensor more
    >
    > The noisier the first sensor is, the more weight the second one gets. If the second were perfect ($\sigma_2\to0$), then $K\to1$ and we'd ignore the first.
    
    > [!example] Two distance sensors
    >
    > For $\sigma_1=2$ m and $\sigma_2=1$ m:
    >
    > $$
    > K=\frac{4}{4+1}=0.8,\qquad P=(0.2)^2(4)+(0.8)^2(1)=0.8\text{ m}^2
    > $$
    >
    > This is lower than either sensor alone (4 m² and 1 m²), so even the worse sensor helped.
    

### Code and Algorithms

Only include this if the source has code, or if an algorithm is easier to follow as code.

- Explain the idea and the math first, then show the code.
- Show only the part that carries the idea, and leave out imports, logging, and argument parsing. If it's from a provided codebase, name the file and function.
- Connect the code to the math. Point out which line implements which equation, and which variable is which symbol.
- For algorithms, give the inputs, outputs, and numbered steps, then trace through a small example by hand.
- If you show an output, it should come from actually running the code. If you couldn't run it, say so.

### Diagrams and Figures

- **When to include one**: if the reader would otherwise have to picture a layout, a shape, a trend, or a flow in their head, draw it. Don't include decorative figures.
- **Figures in the source**: try to recreate every one that teaches something.
    - Keep what it's showing, including all labels and values that matter. You may clean up the layout, colors, and wording.
    - Match the symbols to the ones used in the note.
    - If the exact data isn't available, recreate the shape and label it as illustrative.
    - If it can't be recreated faithfully (e.g. a photo, medical scan, or dense map), embed the original image instead. If that's not possible either, describe what it shows and where to find it in the source.
- **Which tool to use**:
    
    | Type of figure | Tool |
    | --- | --- |
    | Flowcharts, pipelines, architectures, state machines, dependency graphs | Mermaid |
    | Plots, distributions, geometry, coordinate frames, free-body diagrams | Python (`matplotlib`), saved as an image |
    | Comparisons and parameter lists | Markdown table |
    | Matrix structure | LaTeX |
    
- **Placing it in the note**:
    - Only place a figure once the reader has all the context to understand it. Go through every axis, curve, legend entry, marker, color, and annotation, and check that each one was explained before the figure.
    - Introduce the figure in the text before it appears. Say:
        1. Which question it answers
        2. What is plotted, and why these cases were chosen (e.g. “0 and 11 m/s are the slowest and fastest speeds, so all others fall in between”)
        3. What each curve is there for (e.g. “the line is the formula from above, so we can check it against the measurements”)
        4. What to look for
    - Afterwards, explain what it shows, and what follows from it.
    - Number every figure, including Mermaid diagrams, and refer to it by that number everywhere: “Figure 2 shows…”, not “the figure”, “the plot below”, or “the previous plot”.
        - Count in order of appearance, and start again at 1 in each part of a series. For a figure in another part, name both (e.g. “Figure 6 in part 2”).
        - The number goes in the caption and the text. The image itself doesn't need a label.
        - If a figure has several panels, letter them in reading order, and say which one is which the first time (e.g. “Figure 2b (right)”). After that, “Figure 2b” is enough.
        - If you add, move, or remove a figure, update the numbers and every mention of them.
    - Add a caption in italics below the figure, starting with its number. It should state the takeaway, not just the topic:
        
        ```markdown
        ***Figure 2.** Drag grows until it cancels the weight (2a), so the speed levels off (2b).*
        ```
        
    - Save images in a `figures/` folder next to the note, with descriptive filenames and alt text. Keep the script that generated each image in the same folder, so it can be edited later.
- **Plots**:
    - Label both axes with the quantity and units. Label curves directly, or use a legend.
    - Mark the point being discussed (e.g. the minimum, the crossover, the operating point) on the plot itself.
    - Generate the curve from the actual equation or data in the note, with the parameter values stated.
    - **Plots that are easy to misread**: if it isn't obvious how the data became the points (e.g. several runs are merged into one line, or time was removed from the axes), explain it in a few sentences before the plot: how one test was done, and what a single point means. If that isn't enough, first show a simple version with a single case.
        - **Example**: in a plot of acceleration against speed, say that the speed is the current one, and not the speed at which the test started.
        - Only do this for the few plots that need it. Most plots are clear from their axes and a short introduction, and extra explanation makes them harder to read. Concision and clarity come first.
- **Geometry and physical setups**: draw the coordinate axes, name the frames, and label every length, angle, and vector that the derivation uses.
- **System and process diagrams**:
    - The nodes should include the component/process name and a brief explanation of what it does. If it's from a provided codebase, include the filename or function name as well.
    - The arrows should be labeled with what's being passed, using the note's symbols. Include rates if the source gives them.
    - Decisions should be a differently colored node containing the condition, with arrows covering all cases (e.g. “yes/no”).
    - Follow a complex diagram with an explanation that walks through it in order, or a table of each component with its inputs and outputs.
- **Legibility**: use readable font sizes and colors with enough contrast. Don't rely on color alone to tell things apart; use labels, line styles, or markers as well.
- **Build up complex figures** the same way as the explanation: show the simple version first, then the version with the new piece added. Don't reuse a figure from a later section if it contains things that haven't been introduced yet.
- Look at every rendered figure before finishing. Check for overlapping labels, cut-off text, and mismatches with the equations.

### Reference Guide

- The following samples should have also been attached along with this guide:
    - “Sample_Lecture_Note_Aerodynamics.md” is the main reference. It was made from a real 17-page lecture summary, so it also shows how to reorder a source, fill in skipped steps, list corrections, and recreate hand-drawn figures. It follows all rules in this guide, including highlights, explaining figures before they appear, and separating things that look related.
    - “Sample_Lecture_Note.md” is a shorter note on stereo depth. It shows a part in the middle of a series, and a Mermaid diagram. It was written before highlights were added, so it doesn't contain any.
- Study how they open, how they add one complication at a time, how short their paragraphs are, and how they handle callouts, derivations, and figures. Don't copy their section titles or length, since those depend on the source material.

### Previewing in VS Code

The callouts and colors need two VS Code extensions. Without them, callouts appear as plain block quotes that start with `[!type]`.

1. **Markdown GitHub Alerts & Obsidian Callouts** (`saeris.markdown-github-alerts`): turns `> [!type]` block quotes into callouts.
2. **Lecture Note Styles** (`vscode-extension/lecture-note-styles.vsix`, next to this guide): adds the emoji, label, and color of each type, and the color of the highlights.

- To set up a new computer, open the Extensions panel → “…” → “Install from VSIX…”, and pick the second one. The first is installed along with it.
- To change a color or label, edit `vscode-extension/lecture-notes.css`, increase the version in `package.json`, run `build_vsix.py`, and install it again.
- Don't put custom HTML or CSS in the notes to get around these styles, apart from the green recalls and the highlights.

### Before Finishing

1. Go through the source(s) one last time, page by page. Is every definition, result, figure, and example covered?
2. Read the note as a beginner, from top to bottom:
    - Is there any symbol, term, constant, or step that hasn't been explained by the time it's used?
    - For every figure, is each legend entry, curve, and annotation explained before the figure, including why it's there?
    - Does every figure have a number, and does every mention use the right one?
    - Is there a plot where a reader could misunderstand what a single point means? If so, is it explained before the plot, in a few sentences?
    - Do any two things share a name, input, or symbol? Does the note say outright whether they're related?
    - At the end of each section, write down the questions you'd still have. Answer each of them where it comes up.
    - Can you say at any point what the end goal is, and how the current section contributes to it?
3. Re-check the math: signs, units, indices, and every numerical example.
4. Is every sentence needed? Is anything explained twice?
5. Skim it: read only the headings, callout titles, highlights, and red equations. Do they tell the main story? Is every example, derivation, and recall in its own format?
6. Do all equations, callouts, diagrams, images, and links render?
7. When handing over the note, list any corrections made to the source, anything unreadable, and any substantial additions.

### Math Notation Conventions

If you are required to include any math, derivations, etc:

#### Vectors/Rotations

- $[\bold p]^A$: position vector in frame A
- $[\bold p]^A_i$: position vector in frame A at time (frame) i
- $[\bold q]^{BA}$: quaternion representing rotation from frame A → B
- $[\bold q]^{A_iA_{i-1}}$: quaternion representing rotation from frame A at time i-1 → frame A at time i
- $([\bold q]^{BA})^*$: conjugate of the quaternion
- $[\bold R]^{BA}$: rotation matrix representing the rotation from frame A → B
- $\underbrace{
[\bold R|\bold t]^{IC}
}_{\bold K}$
: intrinsic matrix from camera frame → image frame
- $\underbrace{
[\bold R|\bold t]^{CW}
}_{\bold T}$: extrinsic matrix from world frame → camera frame
- Coordinate frames:
    - $W$: World (global)
    - $B$: Body
    - $C$: Camera
    - $I$: pixel (image)
- Angular velocity of frame $B$ relative to frame $A$, expressed in frame $B$:
    
    $$
    [\boldsymbol\omega^{BA}]^B=\begin{bmatrix}
    p\\q\\r
    \end{bmatrix}
    $$
    
    where: $p,q,r$ is the roll rate, pitch rate, yaw rate, respectively
    
- The angular velocity vector $[\boldsymbol\omega^{BA}]^B$ can be expressed as a skew-symmetric matrix $[\boldsymbol\Omega^{BA}]^B$:
    
    $$
    [\boldsymbol{\Omega}^{BA}]^B=
    [\bold K(\boldsymbol\omega^{BA})]^B=
    \begin{bmatrix}
    0&-r&q\\
    r&0&-p\\
    -q&p&0
    \end{bmatrix}
    $$
    

**State Estimation**

- $\hat{\bold x}_k^-$: a-priori state estimate at timestep $k$
- $\hat{\bold x}_k^+$: a-posteriori state estimate at timestep $k$
- $\hat{\bold P}_k^-$: a-priori covariance estimate at timestep $k$
- $\hat{\bold P}_k^+$: a-posteriori covariance estimate at timestep $k$
- $v_{k-1}$: process noise at timestep $k-1$
- $w_k$: measurement noise at timestep $k$
- Mean (Expectation):
    
    $$
    \mu^x_k=E[x_k]
    $$
    
- Variance:
    
    $$
    \Sigma^{xx}_k=E[(x_k-\mu^x_k)(x_k-\mu^x_k)^\top]
    $$
    
- Covariance:
    
    $$
    \Sigma^{xy}_k=E[(x_k-\mu^x_k)(y_k-\mu^y_k)^\top]
    $$
    
- Vector/matrix transposition:
    
    $$
    [\bold a]^\top
    $$