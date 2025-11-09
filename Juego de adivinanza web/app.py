from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "mi_clave_secreta"  # Necesario para usar session

# Dificultad: intentos máximos
DIFFICULTY_LEVELS = {
    "Fácil": 10,
    "Medio": 7,
    "Difícil": 5
}

@app.route("/", methods=["GET", "POST"])
def index():
    if "secret_number" not in session:
        # Inicializamos la sesión si aún no existe
        session["secret_number"] = random.randint(1, 100)
        session["attempts_left"] = DIFFICULTY_LEVELS.get("Medio")  # Por defecto Medio
        session["difficulty"] = "Medio"
        session["message"] = ""
    
    if request.method == "POST":
        # Cambiar dificultad
        if "difficulty" in request.form:
            chosen = request.form["difficulty"]
            session["difficulty"] = chosen
            session["attempts_left"] = DIFFICULTY_LEVELS[chosen]
            session["secret_number"] = random.randint(1, 100)
            session["message"] = f"Dificultad cambiada a {chosen}. ¡Nuevo número generado!"
            return redirect(url_for("index"))
        
        # Procesar intento
        try:
            guess = int(request.form["guess"])
            if guess == session["secret_number"]:
                session["message"] = f"¡Correcto! 🎉 Era {session['secret_number']}"
                session["attempts_left"] = 0
            else:
                session["attempts_left"] -= 1
                if session["attempts_left"] <= 0:
                    session["message"] = f"Se acabaron los intentos 😢. Era {session['secret_number']}"
                elif guess < session["secret_number"]:
                    session["message"] = "Demasiado bajo"
                else:
                    session["message"] = "Demasiado alto"
        except ValueError:
            session["message"] = "Ingresa un número válido"
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        message=session.get("message", ""),
        attempts_left=session.get("attempts_left", 0),
        difficulty=session.get("difficulty", "Medio")
    )

if __name__ == "__main__":
    app.run(debug=True)
