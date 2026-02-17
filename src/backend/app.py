from flask import Flask, request, session, jsonify
from flask_cors import CORS  # 允许跨域
from dataBaseHelper import LoginDataBase
import time
import llm
import os
from werkzeug.utils import secure_filename
from audio import evaluate_audio
UPLOAD_FOLDER = 'uploads'  # 保存音频文件的目录
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app = Flask(__name__)
app.secret_key = 'your_secret_key'
CORS(app)  # 允许跨域请求
DB_PATH = '/home/ubuntu/vue01/src/backend/database/login.db'
dataBase = LoginDataBase(DB_PATH)


@app.route("/login", methods=["POST"])
def login():
    data = request.json  # 获取 JSON 数据
    username = data.get("username")
    password = data.get("password")
    return_data = dataBase.query_userData(username=username)
    if return_data['success']:
        if password == return_data['password']:
            session["username"] = username
            role = return_data["role"]
            return jsonify({"success": True, "message": "login success","username": username, "role": role})
        else:
            return jsonify({"success": False, "message": "Password error"})
    else:
        return jsonify({"success": False, "message": "User does not exist"})


@app.route("/create_new_user", methods=["POST"])
def create_new_user():
    data = request.json  # 获取 JSON 数据
    username = data.get("userId")
    password = data.get("userPassword")
    role = data.get("type")
    return_data = dataBase.insert_userData(username=username, password=password, role=role)
    return jsonify(return_data)


@app.route("/post_question", methods=["POST"])
def post_question():
    data = request.json  # 获取 JSON 数据
    title = data.get("title")
    description = data.get("description")
    Qtype = data.get("type")
    return_data = dataBase.insert_QData(title=title, description=description, Qtype=Qtype)
    return jsonify(return_data)


@app.route('/get_questions', methods=['GET'])
def get_questions():
    return_data = dataBase.query_questions()
    print(return_data)
    return jsonify(return_data)


@app.route('/get_question/<string:question_title>', methods=['GET'])
def get_question(question_title):
    return_data = dataBase.query_question_by_title(question_title)
    print(return_data)
    return jsonify(return_data)


@app.route("/evaluate_writing", methods=["POST"])
def evaluate_writing():
    data = request.json  # 获取 JSON 数据
    inputText = data.get("input")
    title = data.get("title")
    description = data.get("description")
    result = llm.get_writing_score(essay_prompt=description, essay_text=inputText)
    a = {'task': 'Some people think students should learn more practical skills at school. Do you agree or disagree?',
          'scores': {'Task Response': 
                     {'score': 4, 'comment': 'The essay is incomplete and does not fully address the prompt. A clear position is missing, and there are no developed arguments or examples to support any stance.'},
                       'Coherence and Cohesion': {'score': 3, 'comment': 'The essay lacks structure as it is incomplete. There is no evidence of logical sequencing or paragraphing, making it difficult to follow the intended argument.'},
                       'Lexical Resource': {'score': 3, 'comment': "The provided content is too brief to evaluate vocabulary range. However, based on what's given, the vocabulary is basic and limited."}, 'Grammatical Range and Accuracy': {'score': 3, 'comment': 'The sentence started is grammatically correct but unfinished. There is insufficient evidence of a variety of structures or accuracy due to the incomplete nature of the essay.'}},
                         'overall_comment': 'The essay is incomplete and therefore significantly hinders the ability to assess all criteria adequately. To improve, the writer should ensure that the essay addresses all parts of the task with a clear position, supported by relevant examples. Additionally, focusing on expanding vocabulary and using a wider range of grammatical structures would enhance the quality of the response. Completing the essay will provide a better opportunity for evaluation across all criteria.'}
    print(description, inputText)
    if result:
        return jsonify({"success": True, "result": result})
    else:
        return jsonify({"success": False, "result": result})


@app.route('/upload_audio', methods=['POST'])
def upload_audio():
    if 'audio' not in request.files:
        return jsonify({'success': False, 'message': 'No audio file uploaded'})

    audio = request.files['audio']
    question_content = request.form.get('question_content')
    question_type = request.form.get('question_type')
    if audio.filename == '':
        return jsonify({'success': False, 'message': 'No selected file'})

    filename = secure_filename(audio.filename)  # 防止奇怪文件名
    filename = str(int(time.time()*1000)) + filename
    save_path = os.path.join(UPLOAD_FOLDER, filename)
    audio.save(save_path)
    try:
        result = evaluate_audio(save_path, question_content, question_type)
        result['detail_scores'] = [ 
        { 'name': 'Accuracy', 'score': f'{result["sentence_scores"]["accuracy_score"]}/5', 'suggestion': '' },
        { 'name': 'Fluency', 'score': f'{result["sentence_scores"]["fluency_score"]}/5', 'suggestion': '' },
        { 'name': 'Standard', 'score': f'{result["sentence_scores"]["standard_score"]}/5', 'suggestion': '' }
      ]
        suggest = llm.generate_comments(question_content, accuracy_score=result["sentence_scores"]["accuracy_score"], 
                              fluency_score=result["sentence_scores"]["fluency_score"], standard_score=result["sentence_scores"]["standard_score"])
        if suggest:
            result['detail_scores'][0]['suggestion'] = suggest['accuracy_comment']
            result['detail_scores'][1]['suggestion'] = suggest['fluency_comment']
            result['detail_scores'][2]['suggestion'] = suggest['standard_comment']
            result['overall_comment'] = suggest['overall_comment']
        return jsonify({'success': True, 'message': 'Audio evaluated successfully', 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

    # return jsonify({'success': True, 'message': 'Audio saved successfully', 'filepath': save_path})
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
