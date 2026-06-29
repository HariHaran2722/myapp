from flask import Flask,jsonify
import psycopg2

app=Flask(__name__)

def get_db():
	return psycopg2.connect(dbname="myappdb",user="myappuser",password="Hari27+*+*",host="localhost")
@app.route('/')

def home():
	return'<h1>My python app</h1><p>Running on my server</p>'

@app.route('/status')

def status():
	return{'Status' : 'Running' , 'App' : 'myapp'}

@app.route('/setup')
def setup():
	conn=get_db()
	cur=conn.cursor()
	cur.execute('''CREATE TABLE IF NOT EXISTS visitors(id SERIAL PRIMARY KEY,visited_at TIMESTAMP DEFAULT NOW())''')
	conn.commit()
	cur.close()
	conn.close()
	return jsonify({'message':'table created'})
@app.route('/visit')
def visit():
	conn=get_db()
	cur=conn.cursor()
	cur.execute('INSERT INTO visitors DEFAULT VALUES')
	conn.commit()
	cur.execute('SELECT COUNT(*) FROM visitors')
	count=cur.fetchone()[0]
	cur.close()
	conn.close()
	return jsonify({'total_visits':count})
if __name__=='__main__':
	app.run(host='0.0.0.0',port=5000) 
