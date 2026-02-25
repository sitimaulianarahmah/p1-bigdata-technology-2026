from pymongo import MongoClient

uri = "mongodb+srv://ana:Ana12345@cluster0.13ohwvh.mongodb.net/?retryWrites=true&w=majority"

try:
    client = MongoClient(uri)
    dbs = client.list_database_names()
    print("Koneksi MongoDB Berhasil!")
    print("Database yang ada:", dbs)
except Exception as e:
    print("Koneksi Gagal:", e)