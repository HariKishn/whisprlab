WhisprLab 🎙️
Speak. Debug. Discover.

A voice-first AI companion for electronics laboratory students, built for the Sarvam AI Year-End Hackathon.
When a circuit fails, you shouldn't have to disconnect every wire and start again.

The problem
In analog and digital circuits labs, students often build experiments on digital IC trainer kits and circuit boards. As connections accumulate, a single wrong wire, missing ground, or unexpected logic output can be difficult to isolate.

Students need a tutor beside them — not another chat window that demands typing while their hands are occupied with wires and probes.

WhisprLab is designed to let students describe a problem aloud, receive spoken guidance, check one measurement at a time, and continue the conversation without typing prompts.
What works in the prototype
- 🎙️ Record a spoken question in the browser.
- 📝 Convert speech to text with Sarvam Saaras.
- 🧠 Generate electronics-focused explanations using Sarvam 105B.
- 🔊 Hear the tutor's response with Sarvam Bulbul.
- 🔁 Continue a lab conversation or start a new session.
- 🧮 A locally tested Python circuit engine for full-adder logic and voltage calculations.
The voice pipeline has been demonstrated on a laptop. Additional circuit-tool integration, multilingual testing and mobile deployment are in development; they are not claimed as completed features.
Example conversation
Student: “My full adder has A equal to one, B equal to zero and carry-in equal to one. The sum LED is on, but the carry LED is off.”

WhisprLab should guide the student:
1. The expected sum is zero and the expected carry-out is one.
2. Switch off the trainer before changing any wiring.
3. Verify the inputs and common ground.
4. Check intermediate XOR and AND outputs against the circuit diagram.
5. Report the next measured value so the tutor can narrow down the fault.
This is an illustrative debugging scenario, not a claim of automatic physical wire recognition.
Learning areas
Area	Scope
Digital electronics	Logic gates, truth tables, half/full adders, combinational and sequential circuits
Analog electronics	Diodes, transistors, amplifiers, rectifiers and basic circuit measurements
Oscilloscope assistance	Time/div, volts/div, period, frequency, amplitude and measurement interpretation
Network analysis	KCL, KVL, Ohm's law, nodal and mesh analysis
Network theorems	Superposition, Thévenin, Norton and maximum power transfer
Transient analysis	RC, RL and RLC circuit response
Sinusoidal steady-state analysis	Phasors, impedance, resonance and AC power
Two-port networks	Z, Y, h and ABCD parameters
Network graph theory	Nodes, branches, trees, cut-sets and tie-sets
CMOS and VLSI	CMOS inverter, NAND/NOR, pull-up/pull-down logic and switching power
This table describes the intended learning scope. It does not imply that all topics already have dedicated, verified numerical solvers.
Architecture
```mermaid
flowchart TD
    A[Student speaks] --> B[Saaras - Speech to Text]
    B --> C[Sarvam 105B - Electronics Tutor]
    C --> D[Bulbul - Text to Speech]
    D --> E[Student hears guidance]
    E --> A
    C -. Tool integration in development .-> F[Python Circuit Engine]
    F -. Verified calculations .-> C
```
Technology stack
Technology	Role
Sarvam Saaras	Speech recognition
Sarvam 105B	Conversational reasoning and tutoring
Sarvam Bulbul	Spoken responses
Python	Application logic and deterministic circuit calculations
Streamlit	Browser-based interface
GitHub	Source control and development history
Run locally
Requirements: Python, Git, and a Sarvam API key from the Sarvam developer platform.

Open PowerShell or the VS Code terminal:
git clone https://github.com/HariKishn/whisprlab.git
cd whisprlab
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Create a file named .env in the project root:
SARVAM_API_KEY=your_api_key_here
Keep the API key private. Never commit .env or include it in screenshots.

Launch the application:
python -m streamlit run app.py
Allow microphone access in the browser, record a question, and listen to the response.
Roadmap
- [x] First Sarvam API call and initial conversational prototype
- [x] Voice input and spoken output
- [x] Basic conversation sessions
- [x] Local full-adder and voltage calculation tests
- [ ] Verify end-to-end AI tool calling
- [ ] Expand deterministic circuit calculations
- [ ] Interactive oscilloscope measurement assistance
- [ ] Validate Indian-language and code-mixed speech support
- [ ] Deploy a phone-accessible demo
- [ ] Add camera-assisted circuit observation, if reliable
- [ ] Explore continuous, hands-free conversation
Demo
Laptop prototype in development. The hosted demo URL, recorded walkthrough and live test results will be added after verification.
Safety and limitations
WhisprLab is an educational assistant, not a certified measurement or safety system. It cannot see or verify physical wiring in the current voice workflow. Students must verify readings, consult IC datasheets, follow lab safety procedures and power off equipment before rewiring. The prototype is intended for supervised low-voltage educational experiments.
Hackathon
Sarvam AI Year-End Hackathon · Learn a New Skill track

Built by Hari Kishan V, an electronics student building a tool inspired by real laboratory frustrations.

The goal: make electronics labs less frustrating, more accessible and easier to learn — one spoken troubleshooting step at a time.
