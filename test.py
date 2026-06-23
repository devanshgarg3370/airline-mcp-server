import requests

API_KEY = "aa3d96b767a9b5ce8d14b86daf8c9727"


def get_flight_status(flight_iata):
    url = (
        f"http://api.aviationstack.com/v1/flights"
        f"?access_key={API_KEY}"
        f"&flight_iata={flight_iata}"
    )

    response = requests.get(url)

    print("Status Code:", response.status_code)

    data = response.json()

    print("API Response:")
    print(data)

    if "data" not in data:
        print("API Error Found")
        return

    if not data["data"]:
        print("No flight found")
        return

    flight = data["data"][0]

    return {
        "flight": flight["flight"]["iata"],
        "status": flight["flight_status"],
        "departure": flight["departure"]["airport"],
        "arrival": flight["arrival"]["airport"]
    }


print(get_flight_status("AI302"))