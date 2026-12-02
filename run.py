import os
from app import create_app
from extensions import db

app = create_app(os.getenv('FLASK_CONFIG', 'default'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    print("SkillSwap peer-to-peer learning platform is starting at http://127.0.0.1:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
