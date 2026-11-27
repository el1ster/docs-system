from flask import Flask, jsonify
app = Flask(__name__)
ITEMS = {}
@app.get("/item/<int:item_id>")
def get_item(item_id):
    return jsonify(ITEMS.get(item_id))
@app.get("/items")
def list_items():
    return jsonify(list(ITEMS.values()))
@app.post("/suppliers")
def add_supplier():
    return jsonify({"ok": True}), 201
if __name__ == "__main__":
    app.run(port=5001)
