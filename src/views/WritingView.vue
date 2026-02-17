<template>
  <div class="main-page">
    <el-container>
      <el-main style="height: auto;">
        <router-view></router-view> <!-- 用于显示当前路由的组件 -->
        <div class="iYPwfg">
          <div class="left"><img src="https://cdn.apeuni.com/public/admin/practice_assets/q_images/swt_w_ai.png"
              loading="lazy"></div>
          <div class="body">
            <div class="title">Summarize Written Text<div class="SdHDivider-sc-1ne3344 hcCUnB"></div>
            </div>
            <div class="fGnBrF"></div>
            <div class="desc">Read the passage below and summarize it using one sentence. Type your response in the box
              at the bottom of the screen. You have 10 minutes to finish this task. Your response will be judged on the
              quality of your writing and on how well your response presents the key points in the passage.
            </div>
          </div>
        </div>
        <div class="ant-divider ant-divider-horizontal" role="separator"></div>
        <!-- <div class="title">{{ question.title }}</div>
        <div class="desc">{{ question.description }}</div> -->
        <div class="ant-spin-nested-loading">
          <div class="ant-spin-nested-loading">
            <el-select v-model="value" placeholder="Select a question" @change="onSelectQuestion">
              <el-option v-for="item in questions" :key="item.id" :label="item.title" :value="item.title"></el-option>
            </el-select>
            <div class="title"># {{ question.id }} {{ question.title }}</div>
            <div class="question">{{ question.description }}</div>
            <div class="ant-row-flex ant-row-flex-center ant-row-flex-middle"
              style="margin-left: -7px; margin-right: -7px; display: flex; gap: 50px;">
              <div style="padding-left: 7px; padding-right: 7px;" class="ant-col">
              </div>
            </div>
          </div>
          <div class="cRSlsm"></div>
          <textarea ref="compositionInput" rows="12" spellcheck="false" class="ant-input"></textarea>
          <div class="cuNJBv"></div>
          <div class="ant-row-flex ant-row-flex-space-between" style="margin: -10px;">
            <div style="padding: 10px;" class="ant-col"><button @click="submitAnswer" style="margin-right: 15px;"
                type="button" class="ant-btn ant-btn-primary"><span>Submit</span></button><button
                style="margin-right: 15px; color: rgb(123, 130, 255); border-color: rgb(123, 130, 255); background: transparent;"
                hoverstyle="[object Object]" type="button" class="ant-btn SdButton-sc-rcrqz iMYIh"><span>Do
                  over</span></button>
            </div>
          </div>
        </div>
      </el-main>
      <el-dialog
        title="Scoring in progress..."
        :visible.sync="loading"
        width="30%"
        :show-close="false"
        :close-on-click-modal="false"
        :close-on-press-escape="false"
        center>
        <div style="text-align: center;">
          <el-spinner type="circle" style="margin: 20px 0;"></el-spinner>
          <div>Please wait while we evaluate your writing...</div>
        </div>
      </el-dialog>
    </el-container>
  </div>
</template>

<script>
import axios from 'axios'
export default {
  name: 'WritingView',
  data () {
    return {
      value1: 50,
      customStyle: {
        width: '300px', // 设置滑块宽度
        '--el-color-primary': '#19D4BF' // 设置主题色
      },
      questions: [],
      value: '',
      loading: false,
      question: {
        title: '',
        description: '',
        id: ''
      }
    }
  },
  created () {
    this.load_questions()
  },
  methods: {
    load_questions () {
      axios.get('http://127.0.0.1:5000/get_questions', {
      })
        .then(response => {
          if (response.data.success) {
            this.questions = response.data.questions
            if (this.questions.length > 0) {
              this.value = this.questions[0].title
              this.onSelectQuestion()
            }
          }
        })
        .catch(error => {
          console.error(error)
        })
    },
    onSelectQuestion () {
      // console.log(this.value)
      axios.get(`http://127.0.0.1:5000/get_question/${this.value}`)
        .then(response => {
          if (response.data.success) {
            this.question.title = response.data.title
            this.question.description = response.data.description
            this.question.id = response.data.id
          }
        })
        .catch(error => {
          console.error(error)
        })
    },
    submitAnswer () {
      const inputText = this.$refs.compositionInput.value
      if (inputText.length < 30) {
        this.$message.warning('Input is too short, please enter at least 30 characters.')
        return // 终止函数执行
      }
      this.loading = true
      axios.post('https://2e26-2409-8a3c-1c68-8e0-202f-5e02-806-fca7.ngrok-free.app/evaluate_writing', {
        input: inputText,
        title: this.question.title,
        description: this.question.description
      })
        .then(response => {
          if (response.data.success) {
            const result = response.data.result

            // 存入 localStorage，供下个页面使用
            localStorage.setItem('inputText', inputText)
            localStorage.setItem('question_title', this.question.title)
            localStorage.setItem('question_description', this.question.description)
            localStorage.setItem('model_output', JSON.stringify(result)) // 假设 result 是对象
            console.log(result)
            this.$router.push('/writing_score')
          } else {
            this.$message.error('模型评分失败，请稍后重试。')
          }
        })
        .catch(error => {
          console.error(error)
          this.$message.error('请求出错，请检查网络或后端服务。')
        })
        .finally(() => {
          this.loading = false
        })
    }
  }
}
</script>
<style>
.el-header {
  background-color: #B3C0D1;
  color: #333;
  line-height: 60px;
}

.ant-btn-primary {
  color: #fff;
  background-color: #29d2bf;
  border-color: #29d2bf;
  text-shadow: 0 -1px 0 rgba(0, 0, 0, .12);
  box-shadow: 0 2px 0 rgba(0, 0, 0, .045);
}

.ant-btn {
  line-height: 1.499;
  position: relative;
  display: inline-block;
  font-weight: 400;
  white-space: nowrap;
  text-align: center;
  background-image: none;
  box-shadow: 0 2px 0 rgba(0, 0, 0, .015);
  cursor: pointer;
  transition: all .3s cubic-bezier(.645, .045, .355, 1);
  user-select: none;
  touch-action: manipulation;
  height: 32px;
  padding: 0 15px;
  font-size: 14px;
  border-radius: 4px;
  color: rgba(0, 0, 0, .65);
  background-color: #fff;
  border: 1px solid #d9d9d9;
}

.el-aside {
  color: #333;
}

.iYPwfg {
  display: flex;
  flex-direction: row;
  -moz-box-align: center;
  -moz-box-pack: start;
  justify-content: flex-start;
  align-items: flex-start;
}

.iYPwfg .left {
  margin-right: 20px;
}

.iYPwfg .body {
  color: rgb(102, 102, 102);
  text-align: left;
}

.iYPwfg .left img {
  width: 120px;
  height: 120px;
}

.iYPwfg .body .title {
  line-height: 1;
  font-weight: 500;
  font-size: 22px;
}

.iYPwfg .body .desc {
  font-size: 16px;
  line-height: 1.8;
}

.question {
  font-size: 18px;
  line-height: 1.8;
  text-align: left;
  /* 让文本左对齐 */
}

.title {
  line-height: 1;
  font-weight: 500;
  font-size: 22px;
  text-align: left;
  /* 让文本左对齐 */
  line-height: 1.8;
}

.ant-divider-horizontal {
  display: block;
  clear: both;
  width: 100%;
  min-width: 100%;
  height: 1px;
  margin: 24px 0;
  background-color: #e8e8e8;
}

:deep(.el-slider__bar) {
  background-color: #19D4BF !important;
  /* 进度条颜色 */
}

.fSQYjk .ant-slider-rail {
  background-color: rgb(204, 204, 204);
  margin-top: 10%;
  height: 4px;
  transition: background-color .3s;
  width: 280px;
  border-radius: 2px;
}

.cRSlsm {
  height: 16px;
  width: 100%;
}

.cuNJBv {
  height: 16px;
  width: 100%;
}

.fSQYjk {
  width: 230px;
  margin: 0px;
}

.ant-spin-nested-loading {
  position: relative;
}

.main-page {
  padding: 10px 0px 100px;
  margin: 0px auto;
  max-width: 1100px;
}

.ant-input:hover {
  border-color: #50dec9;
  border-right-width: 1px !important;
}

textarea.ant-input {
  max-width: 100%;
  height: auto;
  min-height: 32px;
  line-height: 1.5;
  vertical-align: bottom;
  transition: all .3s, height 0s;
  font-size: 16px;
  background-color: rgb(248, 248, 249);
  white-space: pre-wrap;
}

.ant-input {
  box-sizing: border-box;
  margin: 0;
  font-variant: tabular-nums;
  list-style: none;
  font-feature-settings: "tnum";
  position: relative;
  display: inline-block;
  width: 100%;
  height: 32px;
  padding: 4px 11px;
  color: rgba(0, 0, 0, .65);
  font-size: 14px;
  line-height: 1.5;
  background-color: #fff;
  background-image: none;
  border: 1px solid #d9d9d9;
}
</style>
