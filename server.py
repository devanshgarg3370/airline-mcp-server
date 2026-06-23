from mcp.server.fastmcp import FastMCP
import requests

print("File loaded")

mcp = FastMCP("Airline MCP")

print("MCP object created")

API_KEY = "aa3d96b767a9b5ce8d14b86daf8c9727"


@mcp.tool()
def get_flight_status(flight_iata: str):
    """
    Get live flight status from AviationStack.
    """

    url = (
        f"http://api.aviationstack.com/v1/flights"
        f"?access_key={API_KEY}"
        f"&flight_iata={flight_iata}"
    )

    response = requests.get(url)
    data = response.json()

    if "data" not in data:
        return {"error": data}

    if not data["data"]:
        return {"error": "Flight not found"}

    flight = data["data"][0]

    return {
        "flight": flight["flight"]["iata"],
        "status": flight["flight_status"],
        "departure": flight["departure"]["airport"],
        "arrival": flight["arrival"]["airport"]
    }


if __name__ == "__main__":
    print("Starting MCP server...")
    mcp.run(transport="stdio")