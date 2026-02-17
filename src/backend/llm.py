import os
from openai import OpenAI
import json
import re
os.environ["HTTP_PROXY"] = "http://127.0.0.1:7890"  # 改成自己的代理
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:7890"  # 改成自己的代理

def get_writing_score(essay_prompt, essay_text):
    client = OpenAI(
        # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx",
        api_key="sk-12bed9df2ad94472ae221264f363ac9b", 
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    )
    # === Essay Input ===
    # essay_prompt = "Some people think students should learn more practical skills at school. Do you agree or disagree?"
    # essay_text = """
    # In today’s world, practical skills are becoming more important than ever. I strongly agree that schools should focus more on teaching skills such as cooking, budgeting, or even basic technology usage. These skills can help students prepare for real life and become more independent.
    # ...
    # """
    system_prompt = """
    You are an experienced IELTS writing examiner. Please evaluate the following essay based on the official IELTS Writing Task 2 band descriptors. There are four criteria, each scored out of 9:

    1. Task Response
    - To what extent the essay addresses all parts of the task.
    - Presents a clear position throughout the response.
    - Supports ideas with relevant, well-developed examples and explanations.

    2. Coherence and Cohesion
    - Sequences information and ideas logically.
    - Uses cohesive devices effectively and appropriately.
    - Paragraphing is clear and helps the reader follow the argument.

    3. Lexical Resource
    - Uses a wide range of vocabulary with flexibility.
    - Uses less common vocabulary appropriately.
    - Makes only occasional errors in word choice, spelling, and word formation.

    4. Grammatical Range and Accuracy
    - Uses a wide range of grammatical structures accurately.
    - Makes only occasional errors.
    - Sentences are well-formed and varied.

    Please return the evaluation in JSON format, following this structure:

    {
      "task": "<Essay Prompt>",
      "scores": {
        "Task Response": {
          "score": <integer between 0-9>,
          "comment": "<Short justification for the score>"
        },
        "Coherence and Cohesion": {
          "score": <integer between 0-9>,
          "comment": "<Short justification for the score>"
        },
        "Lexical Resource": {
          "score": <integer between 0-9>,
          "comment": "<Short justification for the score>"
        },
        "Grammatical Range and Accuracy": {
          "score": <integer between 0-9>,
          "comment": "<Short justification for the score>"
        }
      },
      "overall_comment": "<Overall feedback in English, including strengths and areas for improvement>"
    }
    """
    completion = client.chat.completions.create(
        model="qwen-plus", # 此处以qwen-plus为例，可按需更换模型名称。模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models
        messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': f"Essay Prompt:\n{essay_prompt}\n\nEssay Content:\n{essay_text}"}
    ],)

    output_text = completion.choices[0].message.content
    match = re.search(r"```json\s*(\{.*?\})\s*```", output_text, re.DOTALL)
    if match:
        json_str = match.group(1)
        try:
            json_data = json.loads(json_str)
            return json_data
        except json.JSONDecodeError as e:
            print("JSON decode error:", e)
            return None
    else:
        print("No JSON found in the response.")
        return None


def generate_comments(question_content, accuracy_score, fluency_score, standard_score):
    client = OpenAI(
        # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx",
        api_key="sk-12bed9df2ad94472ae221264f363ac9b", 
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    )
    system_prompt = "You are a professional language assessment instructor. Based on the evaluation scores, you are tasked with providing detailed, positive, and constructive feedback to the student."
    prompt = f"""
    The student responded to the following question:
    [{question_content}]

    The evaluation results are:
    - Accuracy: {accuracy_score} out of 5
    - Fluency: {fluency_score} out of 5
    - Standardness: {standard_score} out of 5

    Please generate three short feedback comments (each about 10–20 words) based on the corresponding dimension:
    1. Accuracy comment
    2. Fluency comment
    3. Standardness comment

    Then, provide an overall comment (about 80–100 words) that summarizes the student's performance and offers encouragement or suggestions for improvement.

    Requirements:
    - Use a natural, friendly, and encouraging tone
    - Focus directly on the performance according to the scores, do not restate the question or scores
    - Offer specific advice if a particular score is low, phrased positively and constructively
    """
    out_format = """
- Output strictly in the following JSON format:
    {
      "accuracy_comment": "...",
      "fluency_comment": "...",
      "standard_comment": "...",
      "overall_comment": "..."
    }
"""
    completion = client.chat.completions.create(
        model="qwen-plus", # 此处以qwen-plus为例，可按需更换模型名称。模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models
        messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': prompt+out_format}
    ],)

    output_text = completion.choices[0].message.content
    # print(output_text)
    match = re.search(r"```json\s*(\{.*?\})\s*```", output_text, re.DOTALL)
    if match:
        json_str = match.group(1)
        try:
            json_data = json.loads(json_str)
            return json_data
        except json.JSONDecodeError as e:
            print("JSON decode error:", e)
            return None
    else:
        try:
            json_data = json.loads(output_text)
            return json_data
        except json.JSONDecodeError as e:
            print("JSON decode error:", e)
            return None
