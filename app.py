from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "4ef22647828cc01ea6be491dd1e5ea9a"

@app.route("/", methods=["GET", "POST"])
def home():

    weather = None
    error = None

    if request.method == "POST":

        city = request.form.get("city").strip()

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        try:
            response = requests.get(url)
            data = response.json()

            if str(data["cod"]) == "200":

                weather = {
                    "city": city.title(),
                    "country": data["sys"]["country"],
                    "temperature": data["main"]["temp"],
                    "humidity": data["main"]["humidity"],
                    "pressure": data["main"]["pressure"],
                    "wind": data["wind"]["speed"],
                    "description": data["weather"][0]["description"],
                    "icon": data["weather"][0]["icon"]
                }

            else:
                error = "City not found. Please try again."

        except:
            error = "Error fetching weather data."

    return render_template("index.html", weather=weather, error=error)

if __name__ == "__main__":
    app.run(debug=True)