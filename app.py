
from flask import Flask, render_template_string, request, session, redirect
import unicodedata

app = Flask(__name__)
app.secret_key = "dokad-secret-key"

# Svaki odgovor ima broj godina za koji vraća igrača.
# Format: odgovor: broj godina

questions = [
    {
        "q": "Navedi državu koja se borila na strani Saveznika u Drugom svjetskom ratu.",
        "answers": {
            "brazil": 500,
            "kanada": 300,
            "australija": 300,
            "velika britanija": 100,
            "britanija": 100,
            "ujedinjeno kraljevstvo": 100,
            "sad": 100,
            "sjedinjene americke drzave": 100,
            "sssr": 100,
            "sovjetski savez": 100,
            "francuska": 100,
            "kina": 100
        }
    },
    {
        "q": "Navedi jednu osobu koja je bila rimski car.",
        "answers": {
            "august": 500,
            "klaudije": 500,
            "vespazijan": 500,
            "marko aurelije": 300,
            "traj an": 300,
            "traj an": 300,
            "neron": 100,
            "julije cez ar": 100,
            "julije cezar": 100,
            "konstantin": 100
        }
    },
    {
        "q": "Navedi drevnu civilizaciju.",
        "answers": {
            "hetiti": 500,
            "feničani": 500,
            "fenicani": 500,
            "sumercani": 500,
            "sumerani": 500,
            "egipcani": 100,
            "egipćani": 100,
            "grci": 100,
            "rimljani": 100,
            "babilonci": 300,
            "perzijanci": 300,
            "maya": 300,
            "maye": 300
        }
    },
    {
        "q": "Navedi jednog poznatog srednjovjekovnog vladara.",
        "answers": {
            "alfred veliki": 500,
            "harald hardrada": 500,
            "karloman": 500,
            "karl veliki": 300,
            "karlo veliki": 300,
            "rikard lavlje srce": 300,
            "saladin": 300,
            "ivan bez zemlje": 500,
            "ivan bez zemlja": 500,
            "kralj tomislav": 100,
            "tomislav": 100,
            "sulejman velicanstveni": 100
        }
    },
    {
        "q": "Navedi jednu državu ili carstvo koje je postojalo prije 1500. godine.",
        "answers": {
            "aztecko carstvo": 500,
            "carstvo inka": 500,
            "carstvo mali": 500,
            "bizantsko carstvo": 300,
            "franacka drzava": 300,
            "osmansko carstvo": 100,
            "rimsko carstvo": 100,
            "mongolsko carstvo": 300,
            "stari egipat": 100
        }
    },
    {
        "q": "Navedi poznatog istraživača ili moreplovca iz prošlosti.",
        "answers": {
            "zheng he": 500,
            "zhenghe": 500,
            "bartolomeu dias": 500,
            "amerigo vespucci": 300,
            "vasco da gama": 300,
            "vasco": 300,
            "ferdinand magellan": 300,
            "magellan": 300,
            "kolumbo": 100,
            "kristofor kolumbo": 100
        }
    },
    {
        "q": "Navedi jednog poznatog grčkog filozofa ili znanstvenika.",
        "answers": {
            "demokrit": 500,
            "heraklit": 500,
            "tales": 500,
            "pitagora": 300,
            "arhimed": 300,
            "aristotel": 100,
            "platon": 100,
            "sokrat": 100
        }
    },
    {
        "q": "Navedi jednu osobu iz antičkog svijeta.",
        "answers": {
            "hatshepsut": 500,
            "hatsepsut": 500,
            "tutankamon": 300,
            "ramzes drugi": 300,
            "kleopatra": 100,
            "aleksandar veliki": 100,
            "julije cezar": 100,
            "spartak": 300
        }
    }
]


def normalize(text):
    text = text.lower().strip()
    text = unicodedata.normalize("NFD", text)
    text = "".join(
        c for c in text
        if unicodedata.category(c) != "Mn"
    )
    return " ".join(text.split())


def get_era(year):
    if year > 1800:
        return "MODERNO DOBA", "🏙️", "modern"
    elif year > 1500:
        return "DOBA ISTRAŽIVANJA", "⛵", "explore"
    elif year > 1400:
        return "DOBA KOLUMBA", "🚢", "columbus"
    elif year > 1000:
        return "SREDNJI VIJEK", "🏰", "medieval"
    elif year > 500:
        return "ANTIČKI SVIJET", "🏛️", "ancient"
    elif year > 0:
        return "BIBLIJSKO DOBA", "🐪", "biblical"
    else:
        return "BETLEHEM", "⭐", "bethlehem"


HTML = """
<!DOCTYPE html>
<html lang="hr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DOKAD - Putovanje kroz vrijeme</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    min-height: 100vh;
    color: #fff3d8;
    font-family: Georgia, serif;
    background: #17191f;
    transition: background 1s;
}

body.modern {
    background: linear-gradient(135deg, #172b42, #384e63);
}
body.explore, body.columbus {
    background: linear-gradient(135deg, #173b50, #94704a);
}
body.medieval {
    background: linear-gradient(135deg, #211d31, #654a35);
}
body.ancient {
    background: linear-gradient(135deg, #533d28, #a17b48);
}
body.biblical {
    background: linear-gradient(135deg, #704a2e, #c08b4d);
}
body.bethlehem {
    background: linear-gradient(135deg, #17172e, #55402e);
}

header {
    text-align: center;
    padding: 22px 10px 5px;
}

h1 {
    font-size: 55px;
    letter-spacing: 12px;
    margin: 0;
    color: #f5cb79;
    text-shadow: 0 3px 15px #000;
}

.subtitle {
    letter-spacing: 4px;
    color: #d7c5a5;
}

.container {
    width: 92%;
    max-width: 760px;
    margin: 25px auto;
}

.scene {
    height: 190px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 105px;
    background: linear-gradient(180deg, #ffffff12, #00000055);
    border: 1px solid #ffffff35;
    box-shadow: 0 8px 25px #0005;
}

.panel {
    background: #171717d9;
    border: 1px solid #d5ad6a;
    border-radius: 16px;
    padding: 25px;
    margin-top: 18px;
    box-shadow: 0 10px 30px #0006;
}

.year {
    text-align: center;
    font-size: 65px;
    color: #f5c66f;
    font-weight: bold;
}

.era {
    text-align: center;
    letter-spacing: 3px;
    font-size: 16px;
    color: #e4cda4;
}

.progress-info {
    display: flex;
    justify-content: space-between;
    color: #d6c6a9;
    font-size: 13px;
    margin-top: 25px;
}

.track {
    height: 13px;
    background: #49413a;
    border-radius: 20px;
    overflow: hidden;
    margin-top: 8px;
}

.bar {
    height: 100%;
    background: linear-gradient(90deg, #d29a42, #ffe2a1);
    border-radius: 20px;
    transition: width 0.7s;
}

.question {
    font-size: 23px;
    line-height: 1.4;
    margin: 20px 0;
}

input {
    width: 100%;
    padding: 16px;
    font-size: 18px;
    border-radius: 9px;
    border: 2px solid #a77c43;
    background: #292521;
    color: white;
    outline: none;
}

input:focus {
    border-color: #ffd27c;
}

button {
    width: 100%;
    padding: 15px;
    margin-top: 13px;
    background: #a87537;
    color: white;
    border: 1px solid #e6bd77;
    border-radius: 9px;
    font-size: 17px;
    cursor: pointer;
}

button:hover {
    background: #c28c48;
}

.feedback {
    text-align: center;
    padding: 20px;
    background: #30291f;
    border-radius: 10px;
    margin-top: 18px;
}

.small {
    color: #c9b99c;
    font-size: 13px;
    text-align: center;
}

.restart {
    background: #4a3a2a;
}

@media(max-width: 500px) {
    h1 { font-size: 42px; }
    .year { font-size: 50px; }
    .scene { height: 145px; font-size: 80px; }
    .panel { padding: 18px; }
}
</style>
</head>

<body class="{{ theme }}">
<header>
    <h1>DOKAD</h1>
    <div class="subtitle">PUTOVANJE KROZ VRIJEME</div>
</header>

<div class="container">
    <div class="scene">{{ scene }}</div>

    <div class="panel">
        <div class="era">{{ era }}</div>
        <div class="year">{{ year }}.</div>

        <div class="progress-info">
            <span>2026.</span>
            <span>PUT DO NULTE GODINE</span>
            <span>0.</span>
        </div>

        <div class="track">
            <div class="bar" style="width: {{ progress }}%"></div>
        </div>

        {% if finished %}
            {% if year <= 0 %}
                <h2 style="text-align:center">⭐ STIGAO SI U BETLEHEM! ⭐</h2>
                <p style="text-align:center">
                    Uspješno si putovao kroz povijest do nulte godine.
                </p>
                <div class="scene">🐪 ⭐ 🏠</div>
            {% else %}
                <h2 style="text-align:center">PUTOVANJE JE ZAVRŠENO!</h2>
                <p style="text-align:center">
                    Ostalo ti je još {{ year }} godina do cilja.
                </p>
            {% endif %}

            <p class="small">Ukupno prijeđeno: {{ distance }} godina</p>
            <p class="small">Točnih odgovora: {{ score }}/8</p>

            <form action="/restart">
                <button class="restart">PONOVI IGRU</button>
            </form>

        {% elif feedback %}
            <div class="feedback">
                <h2>{{ feedback }}</h2>
                <p>{{ detail }}</p>
                <form action="/next">
                    <button>SLJEDEĆE PITANJE</button>
                </form>
            </div>

        {% else %}
            <p class="small">PITANJE {{ number + 1 }} / 8</p>
            <div class="question">{{ question }}</div>

            <form action="/answer" method="post">
                <input
                    type="text"
                    name="answer"
                    placeholder="Upiši svoj odgovor..."
                    autocomplete="off"
                    required
                    autofocus
                >
                <button type="submit">POTVRDI ODGOVOR</button>
            </form>

            <p class="small">
                Rjeđi točan odgovor donosi veći pomak kroz vrijeme!
            </p>
        {% endif %}
    </div>
</div>
</body>
</html>
"""


def show():
    year = session.get("year", 2026)
    number = session.get("number", 0)
    score = session.get("score", 0)
    distance = 2026 - year
    finished = number >= 8 or year <= 0

    era, scene, theme = get_era(year)

    feedback = session.get("feedback", "")
    detail = session.get("detail", "")

    question = ""
    if not finished and not feedback:
        question = questions[number]["q"]

    progress = min(100, max(0, distance / 2026 * 100))

    return render_template_string(
        HTML,
        year=year,
        number=number,
        score=score,
        distance=distance,
        era=era,
        scene=scene,
        theme=theme,
        finished=finished,
        feedback=feedback,
        detail=detail,
        question=question,
        progress=progress
    )


@app.route("/")
def home():
    return show()


@app.route("/answer", methods=["POST"])
def answer():
    number = session.get("number", 0)

    if number >= len(questions):
        return redirect("/")

    answer_text = normalize(request.form.get("answer", ""))

    if not answer_text:
        return redirect("/")

    possible_answers = questions[number]["answers"]

    if answer_text in possible_answers:
        points = possible_answers[answer_text]
        year = max(0, session.get("year", 2026) - points)

        session["year"] = year
        session["score"] = session.get("score", 0) + 1

        session["feedback"] = "TOČAN ODGOVOR!"
        session["detail"] = (
            f"Tvoj odgovor vrijedi {points} godina. "
            f"Vratio si se u godinu {year}!"
        )
    else:
        session["feedback"] = "ODGOVOR NIJE PRIZNAT"
        session["detail"] = (
            "Pokušaj s drugim odgovorom. "
            "Ovaj put se vrijeme nije pomaknulo."
        )

    # Pitanje se troši samo ako je odgovor točan.
    # Netočan odgovor može se pokušati ponovno.
    if answer_text in possible_answers:
        session["number"] = number + 1

    return redirect("/")


@app.route("/next")
def next_question():
    session["feedback"] = ""
    session["detail"] = ""
    return redirect("/")


@app.route("/restart")
def restart():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
