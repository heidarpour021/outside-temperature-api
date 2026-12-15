# Testfall

Jag använder Postman för att testa mitt API för utomhustemperatur

## Body

Jag använder följande JSON som utgångspunkt för mina tester


{
    "deviceId": "temp-outside-01",
    "type": "temperature",
    "location": "outside",
    "value": 5.5,
    "unit": "°C",
    "timestamp": "2026-12-04 08:15 +01:00"
}

## Test 1 – Giltig mätning

Jag skickade en temperatur på 5.5 grader med POST. Sedan ändrade jag value till -5.5 och skickade en ny mätning. Efter det använde jag GET för att hämta den senaste mätningen

**Förväntat resultat:** 200 OK och rätt mätdata

**Faktiskt resultat:**

Jag fick 200 OK för både positiv och negativ temperatur. När jag använde GET fick jag tillbaka den senaste mätningen. Testet fungerade som förväntat

## Test 2 – Saknade fält och fel deviceId

Jag tog bort deviceId, type, location, value, unit och timestamp ett i taget. Jag testade också att skriva ett tomt deviceId och ett deviceId med bara blanksteg

**Förväntat resultat:** 400 Bad Request för varje anrop

**Faktiskt resultat:**

Faktiskt resultat: Jag fick 400 Bad Request när jag tog bort obligatoriska fält. Jag fick även 400 när deviceId var tomt eller bara innehöll blanksteg

## Test 3 – Felaktig mätdata

Jag testade att ändra följande värden i body, ett i taget:

- value till "abc"
- value till 1e309
- unit till "%"
- timestamp till "abc"
- timestamp till "2026-12-04 08:15"
- type till "humidity"
- location till "inside"

**Förväntat resultat:** 400 Bad Request för varje anrop

**Faktiskt resultat:**

Faktiskt resultat: Jag fick 400 Bad Request för alla felaktiga värden. API:et gav felmeddelanden beroende på vilken information som var fel