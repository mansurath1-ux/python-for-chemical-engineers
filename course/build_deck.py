"""Builds 'Python for Chemical Engineers' slide deck (HTML -> PDF).
Code and outputs on the slides are read from examples/*.py and examples/*.out,
so every snippet shown is one that was actually run."""
import base64, html, pathlib
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter

ROOT = pathlib.Path(__file__).parent
EX = ROOT / "examples"

# ---------------------------------------------------------------- helpers
FMT = HtmlFormatter(style="github-dark", nowrap=True)

def code_html(src):
    n = src.count("\n") + 1
    size = 17 if n <= 11 else 15.5 if n <= 15 else 14 if n <= 19 else 12.5
    return f'<pre class="code" style="font-size:{size}px">{highlight(src, PythonLexer(), FMT)}</pre>'

def ex(name):
    return code_html((EX / f"{name}.py").read_text().rstrip())

def snippet(src):
    return code_html(src.strip("\n"))

def out(name, size=None):
    t = html.escape((EX / f"{name}.out").read_text().rstrip())
    st = f' style="font-size:{size}px"' if size else ""
    return f'<div class="outlabel">Output</div><pre class="out"{st}>{t}</pre>'

def img(name, h=330):
    b = base64.b64encode((EX / name).read_bytes()).decode()
    return f'<img src="data:image/png;base64,{b}" style="max-height:{h}px;max-width:100%">'

def ul(items, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

MODS = {
    0: ("Getting started", "#334155"),
    1: ("Python basics", "#2563eb"),
    2: ("NumPy & plotting", "#0891b2"),
    3: ("Solving equations", "#7c3aed"),
    4: ("ODEs & dynamics", "#db2777"),
    5: ("Data & curve fitting", "#ea580c"),
    6: ("Optimization", "#16a34a"),
    7: ("Capstone projects", "#b45309"),
    8: ("Answer key & reference", "#475569"),
}
slides = []

def slide(mod, title, body, kind=None):
    name, color = MODS[mod]
    tag = ""
    if kind:
        tag = f'<span class="kind kind-{kind.lower()}">{kind}</span>'
    label = f"Module {mod} · {name}" if 1 <= mod <= 7 else name
    slides.append(f"""
<section class="slide" style="--mc:{color}">
  <div class="top"><span class="mlabel">{label}</span>{tag}</div>
  <h2>{title}</h2>
  <div class="body">{body}</div>
  <div class="foot"><span>Python for Chemical Engineers</span><span class="pg">{{PG}}</span></div>
</section>""")

def two(left, right, lw=58):
    return f'<div class="two" style="grid-template-columns:{lw}fr {100-lw}fr"><div>{left}</div><div>{right}</div></div>'

def note(text, cls="tip"):
    return f'<div class="note {cls}">{text}</div>'

def divider(mod, objectives, why):
    name, color = MODS[mod]
    slides.append(f"""
<section class="slide divider" style="--mc:{color}">
  <div class="dnum">{mod:02d}</div>
  <div class="dtext">
    <div class="dlabel">Module {mod}</div>
    <h1>{name}</h1>
    <div class="dwhy">{why}</div>
    <div class="dobj"><b>By the end you can:</b>{ul(objectives)}</div>
  </div>
  <div class="foot"><span>Python for Chemical Engineers</span><span class="pg">{{PG}}</span></div>
</section>""")

def trial(mod, n, title, tasks, hints, starter=None):
    left = f'<div class="tasks"><h3>Your tasks</h3><ol>' + "".join(f"<li>{t}</li>" for t in tasks) + "</ol></div>"
    right = f'<div class="hints"><h3>Hints</h3>{ul(hints)}</div>'
    if starter:
        right += '<div class="outlabel">Starter code</div>' + snippet(starter)
    slide(mod, f"Trial {n}: {title}", two(left, right, 52) +
          note("Try it yourself first, at least 20 minutes, before you look at the solution. "
               f"The final numbers are in the answer key and the full code is in <code>solutions/trial{n}_solution.py</code>.", "trial"),
          kind="Trial")

def quiz(mod, n, qs):
    cells = ""
    for i, q in enumerate(qs, 1):
        cells += f'<div class="q"><span class="qn">Q{i}</span><div>{q}</div></div>'
    slide(mod, f"Quiz {n}", f'<div class="quiz">{cells}</div>'
          + '<div class="qfoot">Write your answers before running anything. Answers are in the answer key at the back. Score 6 or more out of 7 before moving on.</div>',
          kind="Quiz")

def answers(n, items):
    rows = "".join(f'<tr><td class="an">Q{i}</td><td>{a}</td></tr>' for i, a in enumerate(items, 1))
    slide(8, f"Answer key: Quiz {n}", f'<table class="ak">{rows}</table>', kind="Answers")

def qcode(s):
    return f'<pre class="qc">{html.escape(s.strip())}</pre>'

# ======================================================== TITLE / INTRO
slides.append("""
<section class="slide title">
  <div class="tbg"></div>
  <div class="tcontent">
    <div class="tkicker">A hands-on course · 7 modules · lessons, trials and quizzes</div>
    <h1>Python for<br>Chemical Engineers</h1>
    <div class="tsub">From your first variable to reactor simulation, fitting and optimization</div>
    <div class="tchips">
      <span>NumPy</span><span>Matplotlib</span><span>SciPy</span><span>Pandas</span>
    </div>
  </div>
  <div class="tfig">
    <pre>dCA/dt = -k1·CA
dCB/dt =  k1·CA - k2·CB
dCC/dt =  k2·CB</pre>
  </div>
</section>""")

slide(0, "How to use this deck", two(
    '<div class="legend">'
    '<div><span class="kind kind-lesson">Lesson</span> Concept slides: read and understand.</div>'
    '<div><span class="kind kind-example">Example</span> Real code that has been run. <b>Type it out yourself</b>, don\'t copy and paste. The output shown is what you should get.</div>'
    '<div><span class="kind kind-trial">Trial</span> Hands-on exercises. Solve them yourself, then compare with the solution code.</div>'
    '<div><span class="kind kind-quiz">Quiz</span> Seven quick questions per module. Answers are at the back.</div>'
    '</div>',
    '<h3>A study loop that works</h3><ol class="steps">'
    '<li><b>Read</b> the lesson slides</li>'
    '<li><b>Type and run</b> each example, then change one number and predict what happens</li>'
    '<li><b>Do the trial</b> without looking at the solution</li>'
    '<li><b>Take the quiz</b> and score yourself</li>'
    '<li>Move on once you score <b>6 or more out of 7</b>. Otherwise review that module again</li></ol>'
    + note("Pace: about one module per week, 3–5 hours. The whole course takes 7–8 weeks.")), kind="Lesson")

slide(0, "Course roadmap", """
<table class="grid">
<tr><th>#</th><th>Module</th><th>Python skills</th><th>Chemical engineering applications</th></tr>
<tr><td>1</td><td><b>Python basics</b></td><td>variables, lists, loops, if/else, functions, dicts</td><td>ideal gas, Reynolds number, unit conversion</td></tr>
<tr><td>2</td><td><b>NumPy & plotting</b></td><td>arrays, vectorization, slicing, masks, Matplotlib</td><td>Antoine vapor pressure, plant data screening</td></tr>
<tr><td>3</td><td><b>Solving equations</b></td><td><code>brentq</code>, <code>fsolve</code>, <code>linalg.solve</code></td><td>equations of state, bubble/dew points, equilibrium</td></tr>
<tr><td>4</td><td><b>ODEs & dynamics</b></td><td><code>solve_ivp</code>, events, systems of ODEs</td><td>batch reactor, tank draining, non-isothermal CSTR</td></tr>
<tr><td>5</td><td><b>Data & curve fitting</b></td><td>Pandas, <code>polyfit</code>, <code>curve_fit</code></td><td>Arrhenius parameters, Antoine constants</td></tr>
<tr><td>6</td><td><b>Optimization</b></td><td><code>minimize_scalar</code>, <code>minimize</code>, constraints</td><td>insulation thickness, vessel design, best reactor T</td></tr>
<tr><td>7</td><td><b>Capstone projects</b></td><td>combining everything into an engineering program</td><td>flash drum, PFR, heat exchanger, McCabe–Thiele</td></tr>
</table>""", kind="Lesson")

slide(0, "Setup: pick one option", two(
    '<div class="opt"><h3>Option A: Google Colab (easiest)</h3>'
    '<p>Go to <b>colab.research.google.com</b> and create a new notebook. Nothing to install, and NumPy, SciPy, Pandas and Matplotlib are already there. Good on any laptop.</p></div>'
    '<div class="opt"><h3>Option B: Anaconda + JupyterLab or VS Code</h3>'
    '<p>Install <b>Anaconda</b> (anaconda.com), which includes all the libraries. Write code in JupyterLab or in VS Code with the Python extension. This is what most engineers use day to day.</p></div>'
    '<div class="opt"><h3>Option C: plain Python + pip</h3>'
    '<p>Install Python from python.org, then run this in a terminal:</p>'
    '<pre class="qc">pip install numpy scipy matplotlib pandas</pre></div>',
    '<h3>Check that it works</h3>' + snippet('''import numpy, scipy, matplotlib, pandas
print("numpy", numpy.__version__)
print("scipy", scipy.__version__)
print("All good, let's go!")''')
    + note("<b>Notebook or script?</b> Use notebooks (Colab or Jupyter) for learning and exploring. Use <code>.py</code> scripts for tools you'll run again and again.")), kind="Lesson")

# ======================================================== MODULE 1
divider(1, ["store values with units clearly in variables",
            "use lists, loops and if/elif/else",
            "write reusable functions that <b>return</b> results",
            "avoid the classic traps: 0-based indexing and float comparisons"],
        "The grammar of every program you'll write: variables, decisions, repetition and reusable functions.")

slide(1, "Variables, numbers and units", two(ex("m1_variables"),
    out("m1_variables") + ul([
        "<code>=</code> <b>assigns</b> a value. It doesn't mean 'equals' in the math sense.",
        "<code>5e5</code> is scientific notation for 5 × 10⁵.",
        "Python <b>doesn't track units</b>. Write them in comments and convert everything to SI.",
        "<code>f\"{n:.2f}\"</code> formats a number to 2 decimal places.",
    ]) + note("Habit to build: one variable per line, each with a unit comment.")), kind="Example")

slide(1, "Operators and f-strings", two(
    '<table class="grid sm"><tr><th>Operator</th><th>Meaning</th><th>Example → result</th></tr>'
    '<tr><td><code>+ - * /</code></td><td>arithmetic</td><td><code>7 / 2</code> → <code>3.5</code></td></tr>'
    '<tr><td><code>**</code></td><td>power</td><td><code>2 ** 3</code> → <code>8</code></td></tr>'
    '<tr><td><code>//</code></td><td>whole-number (floor) division</td><td><code>7 // 2</code> → <code>3</code></td></tr>'
    '<tr><td><code>%</code></td><td>remainder</td><td><code>7 % 2</code> → <code>1</code></td></tr>'
    '<tr><td><code>== != &lt; &gt;=</code></td><td>comparison → True/False</td><td><code>3 &gt; 2</code> → <code>True</code></td></tr>'
    '<tr><td><code>and or not</code></td><td>logic</td><td><code>T&gt;300 and P&lt;5</code></td></tr></table>'
    + note("⚠ <code>^</code> is <b>not</b> a power in Python. Use <code>**</code>. Writing <code>x^2</code> silently gives a wrong answer."),
    '<h3>f-string format codes</h3><table class="grid sm"><tr><th>Code</th><th>Gives</th></tr>'
    '<tr><td><code>f"{x:.2f}"</code></td><td><code>3.14</code></td></tr>'
    '<tr><td><code>f"{x:.3e}"</code></td><td><code>3.142e+00</code></td></tr>'
    '<tr><td><code>f"{12345.678:,.1f}"</code></td><td><code>12,345.7</code></td></tr>'
    '<tr><td><code>f"{x:8.2f}"</code></td><td>right-aligned, width 8</td></tr>'
    '<tr><td><code>f"{name:&lt;10}"</code></td><td>left-aligned, width 10</td></tr></table>'
    '<p class="small">Here <code>x = 3.14159</code>. Aligned columns make clean engineering tables.</p>', 55), kind="Lesson")

slide(1, "Lists, indexing and loops", two(ex("m1_lists_loops"),
    '<div class="idx"><div class="idxrow"><span>"N2"</span><span>"O2"</span><span>"Ar"</span></div>'
    '<div class="idxrow lab"><span>[0]</span><span>[1]</span><span>[2]</span></div>'
    '<div class="idxrow lab"><span>[-3]</span><span>[-2]</span><span>[-1]</span></div></div>'
    + out("m1_lists_loops") + ul([
        "Counting starts at <b>0</b>, so the 2nd item is <code>[1]</code>.",
        "<code>[-1]</code> is always the last item.",
        "<code>range(3)</code> gives 0, 1, 2 (it stops <i>before</i> 3).",
        "The indented block runs once for each item.",
    ])), kind="Example")

slide(1, "Decisions: if / elif / else", two(ex("m1_if"),
    out("m1_if") + ul([
        "Python checks the conditions <b>from top to bottom</b> and runs only the <b>first</b> block that's true.",
        "Indentation (4 spaces) defines the block. There are no braces.",
        "Every <code>if</code>, <code>for</code> and <code>def</code> line ends with a <code>:</code>.",
        "Engineering uses: phase checks, flow regimes, alarm limits, valid ranges of a correlation.",
    ])), kind="Example")

slide(1, "Functions: write once, use everywhere", two(ex("m1_functions"),
    out("m1_functions") + ul([
        "<code>def name(inputs):</code> then an indented body.",
        "<code>return</code> sends the answer back. <b>Without it the function returns <code>None</code>.</b>",
        "The docstring <code>\"\"\"...\"\"\"</code> records the units.",
        "Default arguments (<code>P=101325</code>) can be overridden when you call the function.",
        "Keyword calls (<code>rho=998</code>) make it hard to pass inputs in the wrong order.",
    ]) + note("<code>print</code> shows a value to <i>you</i>. <code>return</code> hands it to <i>the program</i>. Use return in functions.", "warn")), kind="Example")

slide(1, "Dictionaries: property tables", two(ex("m1_dict"),
    out("m1_dict") + ul([
        "A dict maps a <b>key → value</b>, like a property table.",
        "Look up by name with <code>Tc[\"CO2\"]</code>, not by position.",
        "Loop over the keys with <code>for name in Tc:</code>.",
        "Good for storing species data, equipment specs and settings.",
    ])), kind="Example")

slide(1, "Floating-point numbers are not exact", two(ex("m1_float"),
    out("m1_float") + ul([
        "Computers store decimals in binary, and 273.15 can't be stored exactly.",
        "The tiny error (≈10⁻¹⁴) doesn't matter physically, but <code>==</code> can still fail.",
        "Compare with a tolerance: <code>math.isclose</code> or <code>abs(a - b) &lt; tol</code>.",
        "Iterative solvers work this way: they stop when the <b>change is smaller than a tolerance</b>.",
    ])), kind="Lesson")

slide(1, "Reading error messages", """
<table class="grid"><tr><th>Error</th><th>Typical cause</th><th>Example</th><th>Fix</th></tr>
<tr><td><code>SyntaxError</code></td><td>missing <code>:</code>, bracket or quote</td><td><code>if T &gt; 300</code></td><td>add the <code>:</code></td></tr>
<tr><td><code>IndentationError</code></td><td>block not indented consistently</td><td>mixed tabs and spaces</td><td>use 4 spaces</td></tr>
<tr><td><code>NameError</code></td><td>variable used before it's defined, or a typo</td><td><code>Temp</code> vs <code>temp</code></td><td>check spelling and case</td></tr>
<tr><td><code>TypeError</code></td><td>wrong type for an operation</td><td><code>[25, 50] + 273.15</code></td><td>use a NumPy array</td></tr>
<tr><td><code>IndexError</code></td><td>position doesn't exist</td><td><code>T[3]</code> on a 3-item list</td><td>remember the last index is <code>len-1</code></td></tr>
<tr><td><code>ZeroDivisionError</code></td><td>divided by zero</td><td><code>(k1-k2)</code> with k1 = k2</td><td>handle the special case</td></tr>
<tr><td>Prints <code>None</code></td><td>function has no <code>return</code></td><td><code>n = P*V/(R*T)</code> only</td><td>add <code>return n</code></td></tr>
</table>""" + note("Read the <b>last line</b> of the error first: it names the problem. The line just above it shows where in your code it happened."), kind="Lesson")

trial(1, 1, "Engineering calculator",
      ["Write <code>psi_to_kPa(p)</code> and <code>F_to_K(T)</code>. Check them with 150 psi and 212 °F.",
       "Write <code>reynolds(rho, v, D, mu)</code> that <b>returns</b> Re.",
       "Write <code>flow_regime(Re)</code>: laminar if Re &lt; 2100, transition if Re ≤ 4000, otherwise turbulent.",
       "For water (ρ = 998 kg/m³, μ = 1.0×10⁻³ Pa·s) in a 5 cm pipe, loop over v = 0.01, 0.05, 0.5 and 2.0 m/s and print a neat table of v, Re and regime."],
      ["1 psi = 6.894757 kPa", "K = (°F − 32)·5/9 + 273.15",
       "Use <code>f\"{Re:9,.0f}\"</code> for aligned columns",
       "Test the boundary cases: what should Re = 2100 give?"])

quiz(1, 1, [
    "What does this print?" + qcode("print(7 / 2, 7 // 2, 7 % 2)"),
    "What does this print?" + qcode("T = [300, 350, 400]\nprint(T[1], T[-1], len(T))"),
    "This prints <code>None</code>. Why?" + qcode("def moles(P, V, T, R=8.314):\n    n = P * V / (R * T)\nprint(moles(101325, 0.0224, 273.15))"),
    "Why does this crash, and how can you fix it?" + qcode("T_C = [25, 50, 75]\nT_K = T_C + 273.15"),
    "Which comparison of floats is safe?<br>(a) <code>x == 0.3</code> &nbsp;(b) <code>math.isclose(x, 0.3)</code><br>(c) <code>x is 0.3</code> &nbsp;(d) <code>str(x) == \"0.3\"</code>",
    "What does this print?" + qcode("for P in [1, 5, 12]:\n    if P > 10:   print(\"relief\")\n    elif P > 4:  print(\"alarm\")\n    else:        print(\"normal\")"),
    "What do <code>f\"{3.14159:.2f}\"</code> and <code>f\"{12345.678:,.1f}\"</code> give?",
])

# ======================================================== MODULE 2
divider(2, ["explain why arrays beat lists for numerical work",
            "do math on whole arrays without loops (vectorization)",
            "slice data and filter it with boolean masks",
            "make clear, labelled engineering plots"],
        "NumPy is the engine under all of scientific Python. Once you think in arrays, your code gets shorter, faster and easier to read.")

slide(2, "Lists vs NumPy arrays", two(
    '<table class="grid"><tr><th></th><th>List <code>[1, 2, 3]</code></th><th>Array <code>np.array([1, 2, 3])</code></th></tr>'
    '<tr><td><code>* 2</code></td><td><code>[1, 2, 3, 1, 2, 3]</code> (repeats)</td><td><code>[2 4 6]</code> (math)</td></tr>'
    '<tr><td><code>+ 273.15</code></td><td><b>TypeError</b></td><td>adds to every element</td></tr>'
    '<tr><td><code>a * b</code></td><td>TypeError</td><td>element by element</td></tr>'
    '<tr><td>Printed as</td><td><code>[1, 2, 3]</code> (commas)</td><td><code>[1 2 3]</code> (no commas)</td></tr>'
    '<tr><td>Speed</td><td>slow for big data</td><td>10–100× faster</td></tr>'
    '<tr><td>Mixed types</td><td>yes</td><td>one type only</td></tr></table>',
    note("<b>Rule:</b> lists are for collections of <i>things</i> (names, objects). Arrays are for <i>numbers you calculate with</i> (temperatures, concentrations, flows).")
    + snippet('''import numpy as np        # standard alias

T = np.array([25, 50, 75])
print(T + 273.15)   # [298.15 323.15 348.15]''')), kind="Lesson")

slide(2, "Vectorized math and handy functions", two(ex("m2_arrays"),
    out("m2_arrays") + ul([
        "One line computes the molar volume at <b>every</b> temperature, with no loop.",
        "<code>.mean() .max() .min() .sum() .std()</code> give quick statistics.",
        "<code>.argmax()</code> gives the <b>position</b> of the maximum.",
        "<code>linspace(a, b, n)</code>: n points, both ends included. Best for plotting.",
        "<code>arange(a, b, step)</code>: the end is <b>excluded</b>.",
    ])), kind="Example")

slide(2, "Slicing and boolean masks: filtering data", two(ex("m2_masks"),
    out("m2_masks") + ul([
        "<code>T &gt; limit</code> gives an array of True/False values: a <b>mask</b>.",
        "<code>T[mask]</code> keeps only the readings where the mask is True.",
        "<code>mask.sum()</code> counts them, because True counts as 1.",
        "<code>np.argmax(mask)</code> finds the first True.",
        "<code>T[2:-2]</code> drops 2 points from each end. In a model, those are often the boundary points.",
        "Combine conditions with <code>(T &gt; a) &amp; (T &lt; b)</code>. The brackets are required.",
    ])), kind="Example")

slide(2, "Plotting with Matplotlib", two(ex("m2_antoine_plot"),
    img("m2_antoine.png", 300) + ul([
        "Write the function once and it works on a whole array of temperatures.",
        "Where each curve crosses the 760 mmHg line is that liquid's normal boiling point.",
    ]), 55), kind="Example")

slide(2, "Checklist for a good engineering plot", two(ul([
        "<b>Axis labels with units</b>, every time: <code>plt.xlabel(\"T (°C)\")</code>",
        "A <b>legend</b> when there's more than one line",
        "<b>Data as markers</b> (<code>\"o\"</code>) and <b>models as lines</b>",
        "A <b>log scale</b> when the values cover several orders of magnitude: <code>plt.semilogy</code>, <code>plt.loglog</code>",
        "Reference lines for limits: <code>plt.axhline</code> and <code>plt.axvline</code>",
        "<code>plt.grid(alpha=0.3)</code> for readability",
        "Save before you show: <code>plt.savefig(\"fig.png\", dpi=150)</code>",
    ], "big"),
    '<h3>Several plots in one figure</h3>' + snippet('''fig, (ax1, ax2) = plt.subplots(1, 2,
                    figsize=(10, 4))
ax1.plot(t, CA);  ax1.set_ylabel("CA (mol/L)")
ax2.plot(t, T);   ax2.set_ylabel("T (K)")
for ax in (ax1, ax2):
    ax.set_xlabel("t (min)")
fig.tight_layout()''') + note("With an <code>ax</code> object, the commands start with <code>set_</code>: <code>ax.set_xlabel</code>, <code>ax.set_title</code>.")), kind="Lesson")

trial(2, 2, "Boiling points from vapor pressure",
      ["Write <code>antoine(T, A, B, C)</code> that returns P* in mmHg, with T in °C.",
       "Make <code>T = np.arange(0, 120, 0.01)</code> and compute P* for water and ethanol.",
       "Using a <b>boolean mask and no loop</b>, find each liquid's normal boiling point, the first T where P* ≥ 760 mmHg.",
       "Plot both curves on a <b>log y-axis</b> with a dashed line at 760 mmHg. Add labels, units and a legend.",
       "Bonus: store the constants in a dict and loop over the dict."],
      ["Water: A = 8.07131, B = 1730.63, C = 233.426",
       "Ethanol: A = 8.20417, B = 1642.89, C = 230.300",
       "<code>T[P &gt;= 760][0]</code> gives the first matching T",
       "Use <code>plt.semilogy(...)</code> for the log scale"])

quiz(2, 2, [
    "What does this print?" + qcode("print(np.array([1,2,3]) * np.array([4,5,6]))"),
    "What do <code>np.linspace(0, 1, 3)</code> and <code>np.arange(0, 1, 0.5)</code> give?",
    "What does this print?" + qcode("x = np.array([5, 12, 7, 20])\nprint(x[x > 6], (x > 6).sum())"),
    "For the same <code>x</code>, what does <code>x.argmax()</code> return? Is it the maximum value?",
    "What does this print?" + qcode("a = np.arange(6)\nprint(a[1:4], a[-2:])"),
    "You have one million temperatures in °C. Why is <code>T + 273.15</code> on an array better than a <code>for</code> loop?",
    "Your data cover 0.001 to 1000 Pa. Which plotting function shows that range best?",
])

# ======================================================== MODULE 3
divider(3, ["rewrite any equation in the form f(x) = 0",
            "solve one equation with <code>brentq</code> or <code>fsolve</code>",
            "solve linear systems with <code>np.linalg.solve</code> and nonlinear systems with <code>fsolve</code>",
            "apply this to equations of state and phase equilibrium"],
        "Most engineering equations can't be solved by hand rearranging: equations of state, VLE, friction factors, equilibrium. Python solves them numerically.")

slide(3, "Root finding: the big idea", two(
    '<h3>Step 1: move everything to one side</h3>'
    '<p class="eq">x³ = 2x + 5 &nbsp;⟶&nbsp; f(x) = x³ − 2x − 5 = 0</p>'
    '<h3>Step 2: pick a solver</h3>'
    '<table class="grid sm"><tr><th></th><th><code>brentq(f, a, b)</code></th><th><code>fsolve(f, x0)</code></th></tr>'
    '<tr><td>Needs</td><td>a bracket [a, b] with a <b>sign change</b></td><td>an initial guess</td></tr>'
    '<tr><td>Guaranteed to work?</td><td>yes, if the bracket is valid</td><td>no, it can wander off</td></tr>'
    '<tr><td>Unknowns</td><td>1</td><td>1 or many (systems)</td></tr>'
    '<tr><td>Returns</td><td>a number</td><td>an <b>array</b>, so use <code>[0]</code></td></tr></table>',
    '<h3>Step 3: always plot f(x) first</h3>' + snippet('''x = np.linspace(-3, 3, 200)
plt.plot(x, x**3 - 2*x - 5)
plt.axhline(0, c="k")   # roots are where
plt.show()              # the curve crosses 0''')
    + note("The plot shows <b>how many</b> roots there are and roughly <b>where</b>. That gives you your bracket or initial guess.")
    + note("Cubic equations of state can have 3 roots: the smallest is the liquid volume and the largest is the vapor volume. Your bracket decides which one you get.", "warn")), kind="Lesson")

slide(3, "Example: van der Waals equation of state with brentq", two(ex("m3_brentq"),
    out("m3_brentq") + ul([
        "The ideal-gas volume makes a good starting point for the bracket.",
        "Z = 0.73 means CO₂ at 50 bar is <b>far from ideal</b>: the ideal gas law overestimates V by 36%.",
        "Try it: change P to 1 bar. Z should be close to 1.",
    ])), kind="Example")

slide(3, "Example: bubble point with fsolve", two(ex("m3_bubble"),
    out("m3_bubble") + ul([
        "The bubble point is where the first vapor bubble forms: Σ Kᵢxᵢ = 1, with Kᵢ = Pᵢ*/P (Raoult's law).",
        "<code>fsolve</code> returns an array, so <code>[0]</code> takes out the number.",
        "Sanity check: the vapor fractions sum to 1.000 and the vapor is richer in benzene, the lighter component. ✓",
    ]) + note("<b>A trap we hit while writing this course:</b> <code>fsolve</code> passes T in as a 1-element <i>array</i>. Building <code>np.array([Psat(T), ...])</code> inside the residual then made a 2D array, and the answer was wrong <b>without any error</b>. Keep residuals simple, and <b>always check the answer physically</b>.", "warn")), kind="Example")

slide(3, "Systems of equations", two(ex("m3_system"),
    out("m3_system") + ul([
        "<b>Linear</b> (material balances): put them in the form <b>A·x = b</b> and use <code>np.linalg.solve</code>. It's exact and fast.",
        "<b>Nonlinear</b> (equilibrium, kinetics, energy balances): use <code>fsolve</code> and return <b>a list of residuals</b>.",
        "You need as many equations as unknowns.",
        "Check: K = 0.8246 / (0.1754 × 1.1754) ≈ 4.0 ✓",
    ])), kind="Example")

trial(3, 3, "Friction factor and dew point",
      ["<b>Colebrook equation</b> (Darcy friction factor f):<br><span class=\"eq sm\">1/√f = −2 log₁₀( (ε/D)/3.7 + 2.51/(Re·√f) )</span><br>Solve for f with <code>brentq</code> at Re = 10⁵ and ε/D = 10⁻⁴.",
       "Check your answer against a Moody chart.",
       "<b>Dew point:</b> for a <i>vapor</i> of 40% benzene and 60% toluene at 760 mmHg, solve Σ yᵢ/Kᵢ = 1 for T with <code>fsolve</code>.",
       "Find the composition of the first drop of liquid. Is the dew point above or below the bubble point (95.14 °C)? Why?"],
      ["Bracket for f: [10⁻⁴, 0.1]",
       "Pass extra parameters with <code>brentq(f, a, b, args=(Re, eD))</code>",
       "Reuse <code>Psat</code> and the Antoine constants from the bubble-point example",
       "xᵢ = yᵢ·P / Pᵢ*"])

quiz(3, 3, [
    "Rewrite <code>x³ = 2x + 5</code> as a Python function <code>f(x)</code> that equals 0 at the root.",
    "What does <code>brentq</code> need that <code>fsolve</code> doesn't?",
    "What does this print?" + qcode("brentq(lambda x: x**2 - 4, 0, 5)"),
    "What happens here, and why?" + qcode("brentq(lambda x: x**2 - 4, -1, 1)"),
    "<code>T = fsolve(f, 90)</code>, then <code>print(f\"{T:.2f}\")</code> crashes. Why? Give the fix.",
    "You have 4 linear material-balance equations in 4 unknown flows. Which function is the best choice?",
    "A cubic equation of state gives 3 real roots for V. Which one is the liquid molar volume?",
])

# ======================================================== MODULE 4
divider(4, ["turn mass and energy balances into ODEs: accumulation = in − out + generation",
            "solve single and coupled ODEs with <code>solve_ivp</code>",
            "stop a simulation with an event (tank empty, target reached)",
            "simulate a non-isothermal CSTR"],
        "Anything that changes with time or position, such as batch reactors, start-ups, tanks or PFRs, is an ODE. This module is where Python starts to beat hand calculation by a long way.")

slide(4, "Anatomy of solve_ivp", two(snippet('''from scipy.integrate import solve_ivp

def rhs(t, y):              # ORDER: t first, then y
    ...                     # y is a list/array of states
    return [dy1dt, dy2dt]   # one derivative per state

sol = solve_ivp(rhs,
                t_span=(0, 30),     # start, end
                y0=[1.0, 0.0],      # initial values
                t_eval=np.linspace(0, 30, 301))

sol.t        # times, shape (301,)
sol.y        # states, shape (n_states, 301)
sol.y[0]     # first state at every time
sol.success  # check this!'''),
    '<h3>From balance to code</h3>'
    '<p class="eq">Accumulation = In − Out + Generation</p>'
    '<p>For a CSTR with A → B (first order):</p>'
    '<p class="eq">dC<sub>A</sub>/dt = (q/V)(C<sub>Af</sub> − C<sub>A</sub>) − k·C<sub>A</sub></p>'
    + ul(["One ODE for each state variable (concentration, temperature, level, ...)",
          "<code>t_eval</code> only sets where results are <i>reported</i>. The solver picks its own internal steps.",
          "Stiff problems (very fast and very slow reactions together): add <code>method=\"BDF\"</code> or <code>\"LSODA\"</code>."])
    + note("<code>odeint</code> (an older function) uses the order <code>f(y, t)</code>, so copying old code can swap the arguments by mistake.", "warn")), kind="Lesson")

slide(4, "Example: draining tank with an event", two(ex("m4_tank"),
    out("m4_tank") + ul([
        "Torricelli: the outflow speed is √(2gh).",
        "An <b>event function</b> returns a value that crosses zero when something happens.",
        "<code>terminal = True</code> stops the simulation at that point.",
        "The exact time is in <code>sol.t_events[0]</code>.",
        "Both methods give 213 s, so the model is verified ✓",
        "<code>max(h, 0)</code> stops √ of a tiny negative number from causing trouble.",
    ])), kind="Example")

slide(4, "Example: series reactions A → B → C", two(ex("m4_series"),
    img("m4_series.png", 270) + out("m4_series") + ul([
        "Unpack the states with <code>CA, CB, CC = C</code> to keep the code readable.",
        "The total C<sub>A</sub>+C<sub>B</sub>+C<sub>C</sub> should stay at 1. That's a quick mass-balance check.",
    ]), 55), kind="Example")

slide(4, "Example: non-isothermal CSTR (coupled mass and energy balances)", two(ex("m4_cstr"),
    img("m4_cstr.png", 250) + out("m4_cstr") + ul([
        "Two states, C<sub>A</sub> and T, linked through the Arrhenius rate.",
        "The cooling jacket pulls T down to a <b>low-conversion</b> steady state.",
        "Try it: Tc = 305 K or UA = 3×10⁴. The reactor can jump to a <b>hot, high-conversion</b> state (multiple steady states!).",
    ]), 56), kind="Example")

trial(4, 4, "CSTR start-up, second-order reaction",
      ["An isothermal CSTR starts full of solvent (C<sub>A</sub> = 0). Feed C<sub>Af</sub> = 2 mol/L, τ = 5 min, reaction 2A → B with rate k·C<sub>A</sub>², k = 0.4 L/(mol·min).",
       "Write the balance: dC<sub>A</sub>/dt = (C<sub>Af</sub> − C<sub>A</sub>)/τ − k·C<sub>A</sub>²",
       "Simulate 0–30 min with <code>solve_ivp</code> and plot C<sub>A</sub>(t).",
       "Solve the <b>steady state</b> separately with <code>brentq</code>, by setting the derivative to 0. Does the ODE end at the same value?",
       "Find the time at which C<sub>A</sub> reaches 95% of its steady-state value, using a mask."],
      ["Bracket for the steady state: [0, C<sub>Af</sub>]",
       "Use <code>t_eval</code> with 3001 points for a smooth result",
       "<code>t[np.argmax(CA &gt;= 0.95*Css)]</code>",
       "This combines Modules 2, 3 and 4. That's how real problems look."])

quiz(4, 4, [
    "In <code>solve_ivp(f, ...)</code>, what must the signature of <code>f</code> be: <code>f(y, t)</code> or <code>f(t, y)</code>?",
    "You simulate 3 species with <code>t_eval</code> of 301 points. What is <code>sol.y.shape</code>?",
    "Does <code>t_eval</code> control the solver's accuracy? What does it control?",
    "What does <code>event.terminal = True</code> do?",
    "Write the ODE for a first-order reaction in a CSTR: feed C<sub>0</sub>, residence time τ, rate constant k.",
    "A reacting system has rate constants of 10⁻³ and 10⁵ s⁻¹ and the solver crawls. What's the likely cause, and what's the fix?",
    "How could you check that the A→B→C model conserves mass?",
])

# ======================================================== MODULE 5
divider(5, ["load and filter lab or plant data with Pandas",
            "fit straight lines with <code>np.polyfit</code>",
            "fit nonlinear models with <code>curve_fit</code> and report uncertainty",
            "estimate Arrhenius and Antoine parameters from data"],
        "Engineers turn measurements into models: kinetics from lab data, constants from vapor pressures, correlations from pilot plants.")

slide(5, "Pandas: tables of data", two(ex("m5_pandas"),
    out("m5_pandas", 12.5) + ul([
        "<code>pd.read_csv(\"file.csv\")</code> or <code>pd.read_excel(\"file.xlsx\")</code>",
        "Select a column: <code>df[\"T_K\"]</code>, which works like an array",
        "Filter rows with a mask: <code>df[df[\"k\"] &gt; 0.01]</code>",
        "<code>.describe()</code> gives instant statistics",
        "Save results: <code>df.to_csv(\"out.csv\", index=False)</code>",
    ])), kind="Example")

slide(5, "Example: fitting Arrhenius parameters", two(ex("m5_arrhenius"),
    img("m5_arrhenius.png", 250) + out("m5_arrhenius") + ul([
        "<b>polyfit</b>: fits a line to ln k vs 1/T. The slope is −Ea/R.",
        "<b>curve_fit</b>: fits the true nonlinear model and gives the uncertainty, √diag(pcov).",
        "<code>p0</code> is the starting guess. Nonlinear fits need a sensible one.",
    ]), 56), kind="Example")

slide(5, "Checklist for good fitting", two(ul([
        "<b>Plot the data first.</b> Look for outliers and odd trends.",
        "<b>Plot the fit over the data</b>, and then the <b>residuals</b> (data − model). Residuals should look random.",
        "<b>Report uncertainty</b>, for example Ea = 58.5 ± 0.04 kJ/mol.",
        "<b>Units:</b> T must be in <b>K</b> for Arrhenius. Using °C is a common silent error.",
        "<b>Linearizing</b> (taking ln) changes how errors are weighted. It's fine for a first guess, but use curve_fit for the final values.",
        "<b>Don't extrapolate</b> far outside the range of the data.",
        "Poor convergence? Give a better <code>p0</code> or rescale the parameters.",
    ], "big"),
    '<h3>Residual plot</h3>' + snippet('''resid = k - arrhenius(T, A_fit, Ea_fit)
plt.plot(T, resid, "o")
plt.axhline(0, c="k")
plt.xlabel("T (K)"); plt.ylabel("residual")

# R-squared
ss_res = np.sum(resid**2)
ss_tot = np.sum((k - k.mean())**2)
print("R2 =", 1 - ss_res/ss_tot)''')), kind="Lesson")

trial(5, 5, "Fit Antoine constants to vapor-pressure data",
      ["Enter the data below as NumPy arrays (or type them into a CSV file and load it with Pandas).",
       "Fit <code>log10(P) = A − B/(C + T)</code> with <code>curve_fit</code>, with T in °C and P in mmHg.",
       "Compare your A, B and C with the published values for water (8.07131, 1730.63, 233.426).",
       "Plot the data as markers and the fit as a line. Then plot the residuals in mmHg and report the largest error.",
       "<span class=\"small\">T (°C): 20, 30, 40, 50, 60, 70, 80, 90, 100<br>P (mmHg): 17.5, 31.8, 55.3, 92.5, 149.4, 233.7, 355.1, 525.8, 760.0</span>"],
      ["Fit <b>log₁₀ P</b>, not P, so that every point counts equally",
       "<code>p0=[8, 1700, 230]</code> is a good starting guess",
       "The three constants are strongly correlated, so values slightly different from the published ones are normal"])

quiz(5, 5, [
    "Which Pandas command loads <code>data.csv</code>? How do you select the rows where column <code>\"T\"</code> &gt; 350?",
    "To linearize k = A·e<sup>−Ea/RT</sup>, what do you plot on each axis, and what does the slope mean?",
    "What does <code>np.polyfit(x, y, 1)</code> return, and in what order?",
    "What does this print?" + qcode("np.polyfit([0, 1, 2], [1, 3, 5], 1)"),
    "<code>curve_fit</code> returns <code>popt, pcov</code>. How do you get the ±1σ uncertainty of each parameter?",
    "Your Arrhenius fit gives a negative Ea. Name the most likely mistake.",
    "Why is it risky to use the fitted model at temperatures well outside your data?",
])

# ======================================================== MODULE 6
divider(6, ["state an optimization problem: objective, variables, constraints",
            "minimize one variable with <code>minimize_scalar</code>",
            "minimize several variables with bounds and constraints using <code>minimize</code>",
            "maximize something by minimizing its negative"],
        "Engineering is about trade-offs: capital vs operating cost, conversion vs selectivity. Optimization finds the best balance.")

slide(6, "Setting up an optimization problem", two(
    '<table class="grid"><tr><th>Part</th><th>Question</th><th>Example</th></tr>'
    '<tr><td><b>Objective</b></td><td>What do I minimize?</td><td>annual cost ($/yr)</td></tr>'
    '<tr><td><b>Variables</b></td><td>What can I change?</td><td>insulation thickness</td></tr>'
    '<tr><td><b>Bounds</b></td><td>What range is allowed?</td><td>0–50 cm</td></tr>'
    '<tr><td><b>Constraints</b></td><td>What must hold?</td><td>tank volume = 10 m³</td></tr></table>'
    + note("SciPy only <b>minimizes</b>. To maximize profit or yield, minimize <code>-profit</code>."),
    '<h3>Which tool?</h3><table class="grid sm"><tr><th>Problem</th><th>Function</th></tr>'
    '<tr><td>1 variable, with bounds</td><td><code>minimize_scalar(..., method="bounded")</code></td></tr>'
    '<tr><td>several variables</td><td><code>minimize(f, x0)</code></td></tr>'
    '<tr><td>+ bounds and constraints</td><td><code>minimize(..., bounds=, constraints=)</code></td></tr>'
    '<tr><td>linear (blending, scheduling)</td><td><code>scipy.optimize.linprog</code></td></tr>'
    '<tr><td>many local minima</td><td><code>differential_evolution</code></td></tr></table>'
    + note("Local optimizers find the nearest valley. Try several starting points (<code>x0</code>) to make sure you have the best one.", "warn")), kind="Lesson")

slide(6, "Example: optimal insulation thickness", two(ex("m6_scalar"),
    out("m6_scalar") + ul([
        "Thicker insulation means less heat loss but more capital cost. The optimum is in between.",
        "Check analytically: setting d(cost)/dx = 0 gives (1 + 40x)² = 2000·40/9000, so x = 4.95 cm ✓",
        "Always plot the cost against x to <b>see</b> the trade-off.",
    ])), kind="Example")

slide(6, "Example: least steel for a 10 m³ tank", two(ex("m6_minimize"),
    out("m6_minimize") + ul([
        "There are 2 variables (r, h) and 1 equality constraint (volume).",
        "<code>\"eq\"</code> means <code>fun(x) == 0</code>. <code>\"ineq\"</code> means <code>fun(x) &gt;= 0</code>.",
        "Result: <b>h = D</b>, the classic answer for a closed cylinder ✓",
        "Always check <code>res.success</code> and <code>res.message</code>.",
    ])), kind="Example")

trial(6, 6, "Best reactor temperature for an intermediate",
      ["A → B → C in a batch reactor. B is the product you want, and the batch time is fixed at 10 min (C<sub>A0</sub> = 1 mol/L).",
       "k₁ = 1.0×10⁷·exp(−50 000/RT) and k₂ = 5.0×10¹¹·exp(−85 000/RT), both in 1/min.",
       "Write <code>CB(T)</code> using the analytical solution:<br><span class=\"eq sm\">C<sub>B</sub> = C<sub>A0</sub>·k₁/(k₂−k₁)·(e<sup>−k₁t</sup> − e<sup>−k₂t</sup>)</span>",
       "Find the temperature between 280 and 400 K that <b>maximizes</b> C<sub>B</sub>.",
       "Plot C<sub>B</sub> against T and explain the shape: why is there an optimum?"],
      ["Maximize C<sub>B</sub> by minimizing <code>-CB(T)</code>",
       "Use <code>method=\"bounded\"</code> with <code>bounds=(280, 400)</code>",
       "E₂ &gt; E₁, so heating favors the unwanted reaction more"])

quiz(6, 6, [
    "SciPy only minimizes. How do you maximize a profit function <code>P(x)</code>?",
    "What does this give (approximately)?" + qcode("minimize_scalar(lambda x: (x-3)**2 + 1)"),
    "In <code>minimize</code>, what is the difference between <code>{\"type\": \"eq\"}</code> and <code>{\"type\": \"ineq\"}</code>?",
    "Which two attributes of the result should you always check?",
    "Your optimizer gives different answers from different starting points. Why, and what should you do?",
    "Name the three or four parts of an optimization problem statement.",
    "The best closed cylinder has h = D. Explain why physically in one sentence.",
])

# ======================================================== MODULE 7
divider(7, ["structure a complete engineering program",
            "combine solvers, ODEs, data and plots in one tool",
            "verify results with physical sanity checks",
            "build a portfolio of 5 real chemical engineering projects"],
        "Now put it all together. Projects are where the skills stick, and they show employers what you can do.")

slide(7, "How to structure an engineering program", two(snippet('''"""flash_drum.py - isothermal flash calculator
Author, date, assumptions, units."""
import numpy as np
from scipy.optimize import brentq

# 1. INPUTS (one place, with units)
z = np.array([0.3, 0.4, 0.3])
K = np.array([2.8, 1.1, 0.38])

# 2. MODEL (small functions, each tested)
def rachford_rice(beta, z, K): ...

# 3. SOLVE
beta = brentq(rachford_rice, 0, 1, args=(z, K))

# 4. CHECK (physics!)
assert 0 <= beta <= 1
assert np.isclose(x.sum(), 1)

# 5. REPORT (table + plot)'''),
    '<h3>Professional habits</h3>' + ul([
        "<b>Inputs at the top</b>, never buried inside equations",
        "<b>One function, one job.</b> Test each one on a case you can solve by hand",
        "<b>Check the physics:</b> fractions sum to 1, mass is conserved, signs make sense, results match limiting cases",
        "Use <b>descriptive names</b>: <code>T_reactor_K</code>, not <code>x2</code>",
        "Keep your projects in <b>Git or GitHub</b> as a portfolio",
        "Compare against a textbook example or Aspen, if you have it",
    ])), kind="Lesson")

slide(7, "Worked capstone: isothermal flash drum", two(ex("m7_flash"),
    out("m7_flash") + ul([
        "<b>Rachford–Rice:</b> Σ zᵢ(Kᵢ−1) / (1 + β(Kᵢ−1)) = 0, where β = V/F",
        "This function always changes sign between β = 0 and β = 1 when a two-phase solution exists, so <code>brentq</code> is ideal.",
        "Checks: Σx = Σy = 1 ✓, and the light component concentrates in the vapor ✓",
        "<b>Extend it:</b> compute K from Antoine and Raoult (K = P*/P), then find the drum T that gives V/F = 0.5. That's a solve nested inside a solve.",
    ])), kind="Example")

slide(7, "Capstone projects: build your portfolio", """
<div class="proj">
<div><h3>P1 · Flash drum design tool</h3><p>K-values from Antoine and Raoult. Inputs: z, T, P. Outputs: V/F, x and y. Then find the T for a target V/F, and plot V/F against T between the bubble and dew points.</p><p class="sk">Modules 2, 3</p></div>
<div><h3>P2 · Adiabatic PFR</h3><p>Exothermic A → B. Solve the ODEs for conversion and T along the reactor volume. Find the volume for 90% conversion, and check for a hot spot.</p><p class="sk">Modules 4, 6</p></div>
<div><h3>P3 · Heat exchanger sizing</h3><p>Use LMTD to find the area for a duty Q. Compare counter-current and co-current flow. Plot area against the cold outlet T, then find the cheapest design (capital + utilities).</p><p class="sk">Modules 3, 6</p></div>
<div><h3>P4 · McCabe–Thiele column</h3><p>Constant relative volatility α. Step off stages between the operating lines and the equilibrium curve, plot the staircase, and find the minimum reflux.</p><p class="sk">Modules 1–3</p></div>
<div><h3>P5 · Plant data dashboard</h3><p>Load a CSV of process data with Pandas. Compute rolling averages, flag readings outside limits with masks, and plot trends with alarm bands.</p><p class="sk">Modules 2, 5</p></div>
<div><h3>P6 · Kinetics from batch data</h3><p>Fit k by integrating the ODE inside <code>curve_fit</code>: a solver inside a fitter. Find the reaction order and Ea from runs at several temperatures.</p><p class="sk">Modules 4, 5</p></div>
</div>""" + note("Do at least <b>two</b> projects. Put each one on GitHub with a short README covering the problem, the equations and a result plot."), kind="Trial")

# ======================================================== ANSWER KEY
slides.append(f"""
<section class="slide divider" style="--mc:{MODS[8][1]}">
  <div class="dnum">✓</div>
  <div class="dtext"><div class="dlabel">Appendix</div><h1>Answer key & reference</h1>
  <div class="dwhy">Score yourself honestly. For each wrong answer, go back to the slide, re-run the example and change it until you understand why.</div></div>
  <div class="foot"><span>Python for Chemical Engineers</span><span class="pg">{{PG}}</span></div>
</section>""")

answers(1, [
    "<code>3.5 3 1</code>: true division, floor division, remainder.",
    "<code>350 400 3</code>: index 1 is the <b>second</b> item and −1 is the last.",
    "There's no <code>return</code>, so the function returns <code>None</code>. Add <code>return n</code>. The fixed version gives ≈ <b>0.999 mol</b>, because 22.4 L at STP is 1 mol.",
    "A list plus a float raises <code>TypeError</code>. Fix it with <code>np.array(T_C) + 273.15</code> or <code>[t + 273.15 for t in T_C]</code>.",
    "<b>(b)</b> <code>math.isclose</code>, because floats carry tiny rounding errors.",
    "<code>normal</code>, <code>alarm</code>, <code>relief</code>, one per line. Only the first true branch runs.",
    "<code>3.14</code> and <code>12,345.7</code>",
])
answers(2, [
    "<code>[ 4 10 18]</code>: element-by-element multiplication.",
    "<code>[0.  0.5 1. ]</code> (end included) and <code>[0.  0.5]</code> (end excluded).",
    "<code>[12  7 20] 3</code>",
    "<code>3</code>. It's the <b>position</b> of the maximum, not the value (20).",
    "<code>[1 2 3] [4 5]</code>",
    "Vectorized code is shorter, clearer and 10–100× faster, because the loop runs in compiled C.",
    "<code>plt.semilogy</code> or <code>plt.loglog</code>. A log scale shows several orders of magnitude.",
])
answers(3, [
    "<code>def f(x): return x**3 - 2*x - 5</code>",
    "A bracket [a, b] where f(a) and f(b) have <b>opposite signs</b>.",
    "<code>1.999999999999977</code>, which is about 2. Floating point again!",
    "<code>ValueError</code>: f(−1) and f(1) are both −3, so there's no sign change in the bracket.",
    "<code>fsolve</code> returns an <b>array</b>. Use <code>T = fsolve(f, 90)[0]</code>.",
    "<code>np.linalg.solve(A, b)</code>. It's exact for linear systems, with no guess needed.",
    "The <b>smallest</b> root. The largest is the vapor, and the middle one has no physical meaning.",
])
answers(4, [
    "<code>f(t, y)</code>: time first. (<code>odeint</code> uses <code>f(y, t)</code>.)",
    "<code>(3, 301)</code>: one row per state.",
    "No. It only sets the times where results are <b>reported</b>. Accuracy comes from <code>rtol</code>/<code>atol</code>.",
    "It stops the integration when the event function crosses zero.",
    "dC/dt = (C<sub>0</sub> − C)/τ − k·C",
    "The system is <b>stiff</b>. Use <code>method=\"BDF\"</code> or <code>\"LSODA\"</code>.",
    "Check that C<sub>A</sub> + C<sub>B</sub> + C<sub>C</sub> = C<sub>A0</sub> at every time, for example with <code>np.allclose(sol.y.sum(axis=0), 1)</code>.",
])
answers(5, [
    "<code>df = pd.read_csv(\"data.csv\")</code> and <code>df[df[\"T\"] &gt; 350]</code>",
    "Plot ln k (y) against 1/T (x). The slope is −Ea/R and the intercept is ln A.",
    "The coefficients from the highest power down. For degree 1 that's <code>[slope, intercept]</code>.",
    "<code>[2. 1.]</code>, because y = 2x + 1 exactly.",
    "<code>np.sqrt(np.diag(pcov))</code>",
    "T was in <b>°C instead of K</b>, or the sign of the slope was mixed up when computing Ea.",
    "The model is only validated inside the data range. The mechanism, phase or regime can change outside it.",
])
answers(6, [
    "Minimize <code>-P(x)</code>, for example <code>minimize(lambda x: -P(x), x0)</code>.",
    "x ≈ 3.0 and f ≈ 1.0, the bottom of the parabola.",
    "<code>eq</code>: fun(x) = 0. <code>ineq</code>: fun(x) ≥ 0.",
    "<code>res.success</code> (and <code>res.message</code>), plus <code>res.x</code>/<code>res.fun</code> for whether the answer makes physical sense.",
    "There are several <b>local minima</b>. Try many starting points or use <code>differential_evolution</code>.",
    "Objective, decision variables, bounds and constraints.",
    "For a fixed volume, a 'squat' cylinder balances the area of the two ends against the wall. h = D gives the least total surface.",
])

slide(8, "Answer key: trial results", """
<table class="grid"><tr><th>Trial</th><th>Key results to check</th></tr>
<tr><td><b>1</b> Calculator</td><td>150 psi = 1034.2 kPa · 212 °F = 373.15 K · Re = 499 (laminar), 2,495 (transition), 24,950 and 99,800 (turbulent)</td></tr>
<tr><td><b>2</b> Boiling points</td><td>water ≈ 100.00 °C · ethanol ≈ 78.32 °C</td></tr>
<tr><td><b>3</b> Friction / dew point</td><td>Darcy f = 0.01851 · dew point = 101.48 °C, first liquid x<sub>benzene</sub> = 0.216 · dew T &gt; bubble T (95.14 °C), as it should be for a mixture</td></tr>
<tr><td><b>4</b> CSTR start-up</td><td>steady-state C<sub>A</sub> = 0.7808 mol/L (the ODE and brentq agree) · 95% of steady state at t ≈ 4.19 min</td></tr>
<tr><td><b>5</b> Antoine fit</td><td>A ≈ 8.033, B ≈ 1708.8, C ≈ 231.6 · largest error ≈ 0.25 mmHg</td></tr>
<tr><td><b>6</b> Best temperature</td><td>T<sub>opt</sub> ≈ 336.5 K, C<sub>B,max</sub> ≈ 0.674 mol/L (vs 0.178 at 300 K)</td></tr>
</table>""" + note("The full, commented solution code is in the <code>solutions/</code> folder. Compare it with yours: there's often more than one correct way."), kind="Answers")

slide(8, "Cheat sheet", """<div class="cheat">
<div><h4>Basics</h4><pre>x = 3.5          # assign
f"{x:.2f}"       # format
lst[0], lst[-1]  # first, last
for i in range(n):
if a > b: ... elif: ... else:
def f(x): return y
d = {"key": value}</pre></div>
<div><h4>NumPy</h4><pre>import numpy as np
np.array([..]); np.linspace(a,b,n)
a.mean() .max() .argmax() .sum()
a[1:-1]; a[a > 5]
(a > 1) & (a < 5)
np.exp np.log np.log10 np.sqrt
np.isclose(a, b)</pre></div>
<div><h4>Plotting</h4><pre>import matplotlib.pyplot as plt
plt.plot(x, y, "o", label="data")
plt.xlabel("T (K)"); plt.ylabel(..)
plt.legend(); plt.grid(alpha=.3)
plt.semilogy(x, y)
plt.savefig("f.png", dpi=150)
plt.show()</pre></div>
<div><h4>Equations</h4><pre>from scipy.optimize import \\
    brentq, fsolve
brentq(f, a, b, args=(p,))
fsolve(f, x0)[0]
fsolve(eqs, [x0, y0])   # system
np.linalg.solve(A, b)   # linear</pre></div>
<div><h4>ODEs</h4><pre>from scipy.integrate import solve_ivp
def rhs(t, y): return [..]
sol = solve_ivp(rhs, (t0, tf), y0,
        t_eval=t, method="RK45")
sol.t, sol.y, sol.t_events
event.terminal = True</pre></div>
<div><h4>Fitting & optimizing</h4><pre>np.polyfit(x, y, 1)
from scipy.optimize import \\
  curve_fit, minimize, minimize_scalar
popt, pcov = curve_fit(f, x, y, p0)
minimize_scalar(f, bounds=(a,b),
                method="bounded")
minimize(f, x0, bounds=, constraints=)</pre></div>
</div>""", kind="Lesson")

slide(8, "Where to go next: recommended resources", two(ul([
        "<b>pycse: Python Computations in Science and Engineering</b> (J. Kitchin, Carnegie Mellon). A free online book that started as a chemical engineering modeling course: ODEs, nonlinear algebra, optimization, regression and machine learning.<br><span class=\"url\">kitchingroup.cheme.cmu.edu/pycse</span>",
        "<b>Python Programming and Numerical Methods</b> (UC Berkeley). A free book with clear numerical-methods chapters.<br><span class=\"url\">pythonnumericalmethods.studentorg.berkeley.edu</span>",
        "<b>Finlayson, <i>Introduction to Chemical Engineering Computing</i></b>. Equations of state, VLE, reactors and transport, with a Python companion.",
        "<b>LearnChemE</b> (University of Colorado Boulder). Short videos and simulations for the chemical engineering theory behind the code.",
    ]), ul([
        "<b>SciPy documentation</b>: the reference for <code>solve_ivp</code>, <code>fsolve</code> and <code>curve_fit</code>.<br><span class=\"url\">docs.scipy.org</span>",
        "<b>Cantera</b>: kinetics, thermodynamics and transport for reacting systems.",
        "<b>CoolProp</b>: accurate fluid properties (steam tables in code).",
        "<b>Pyomo / GEKKO</b>: large-scale process optimization and control.",
    ]) + note("<b>Next level after this course:</b> boundary-value problems (heat conduction, catalyst pellets), PDEs, process control (transfer functions), and machine learning on process data.")), kind="Lesson")

slide(8, "Progress tracker", """
<table class="grid tracker"><tr><th>Module</th><th>Examples typed and run</th><th>Trial done</th><th>Quiz score (out of 7)</th><th>Date</th></tr>
""" + "".join(f"<tr><td>{i} · {MODS[i][0]}</td><td>☐</td><td>☐</td><td>____ / 7</td><td></td></tr>" for i in range(1, 7)) +
"<tr><td>7 · Capstones</td><td>☐ flash drum</td><td>☐ P__ &nbsp; ☐ P__</td><td>—</td><td></td></tr></table>"
+ note("Print this page and tick off each module as you finish it. Send me your trial code at any time and I'll review it and give feedback."), kind="Lesson")

# ======================================================== RENDER
CSS = (ROOT / "deck.css").read_text()
body = "".join(s.replace("{PG}", str(i + 1)) for i, s in enumerate(slides))
pyg = FMT.get_style_defs(".code")
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Python for Chemical Engineers</title><style>{CSS}\n{pyg}</style></head><body>{body}</body></html>"""
(ROOT / "deck.html").write_text(doc)
print(len(slides), "slides written")
