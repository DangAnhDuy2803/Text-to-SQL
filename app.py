from flask import Flask, request, jsonify, render_template
from core_engine import get_sql_and_data

app = Flask(__name__)

# LOGIC FLASK (BACKEND)
@app.route('/')
def home():
    # Flask tự động tìm file index.html trong thư mục 'templates'
    return render_template('index.html')
# Gửi request
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_question = data.get('question', '')
    # Chuyển câu hỏi sang Core Engine xử lý``
    if not user_question:
        return jsonify({'sql': 'Lỗi', 'data': 'Vui lòng nhập câu hỏi.'})
    
    # Gọi hàm lõi
    sql_query, data_result = get_sql_and_data(user_question)
    
    if isinstance(data_result, list):
        formatted_data = "\n".join([str(row) for row in data_result])
    else:
        formatted_data = str(data_result)
        
    return jsonify({
        'sql': sql_query, 
        'data': formatted_data
    })

if __name__ == '__main__':
    print("🚀 Đang khởi động Server Flask... Truy cập: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)