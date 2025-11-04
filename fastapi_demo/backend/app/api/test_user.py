def test_function(fastAPItestClient):
    res = fastAPItestClient.get("/users")
    print(res.json())
