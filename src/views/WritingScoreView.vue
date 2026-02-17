<template>
  <div class="main-page">
    <el-container>
      <el-main style="background-color: #ffffff; padding: 10px;height: auto;display: flex;justify-content: space-between;
      align-items: flex-start; height: auto;width: auto; ">
        <!-- 左侧部分 -->
        <el-aside width="650px" style="padding: 2px; height: auto; margin-top: 2px;">
          <div class="title">{{ question_title }}<div class="SdHDivider-sc-1ne3344 hcCUnB"></div>
          </div>
          <div class="white-line"></div>
          <textarea rows="12" class="ant-show" readonly style="width:100%;" :value="question_description"></textarea>
          <div class="title">My Composition<div class="SdHDivider-sc-1ne3344 hcCUnB"></div>
          </div>
          <div class="composition">{{ compositionText }}</div>
          <div class="white-line"></div>
        </el-aside>
        <el-aside style="padding-top: 2px;padding-left: 40px; height: auto; width: auto;">
          <div style="padding: 10px;font-size: 1px;" class="ant-col">
            <button disabled="" class="score-btn"
              style="background-color: rgb(123, 130, 255); color: #ffffff; border-color: rgb(123, 130, 255);"><span>Ai
                Scoring</span></button>
            <button
              style="margin-right: 15px; color: rgb(123, 130, 255); border-color: rgb(123, 130, 255); background: transparent;"
              hoverstyle="[object Object]" type="button" class="score-btn"><span>Ai Error Correction</span></button>
            <button
              style="margin-right: 15px; color: rgb(123, 130, 255); border-color: rgb(123, 130, 255); background: transparent;"
              hoverstyle="[object Object]" type="button" class="score-btn"><span>Teacher Rating</span></button>
          </div>
          <div class="rounded-box">
            <div v-if="scoreData">
              <div v-for="(item, key) in scoreData.scores" :key="key" style="margin-bottom: 10px;">
                <strong style="font-size: 15px;">{{ key }}: Score: {{ item.score }}</strong>
                <div style="font-size: 12px; color: #555;">Comment: {{ item.comment }}</div>
              </div>

              <hr style="margin: 15px 0;">
              <div>
                <strong>Overall Score:</strong> {{ averageScore }}
              </div>
              <div style="margin-top: 10px;">
                <strong>Overall Comment:</strong>
                <div style="font-size: 14px; color: #555;">{{ scoreData.overall_comment }}</div>
              </div>
            </div>
            <div v-else>
              <em>No scoring result available.</em>
            </div>
          </div>
        </el-aside>
      </el-main>
    </el-container>
  </div>
</template>

<script>

export default {
  name: 'WritingScoreView',
  data () {
    return {
      value1: 50,
      compositionText: localStorage.getItem('inputText'),
      question_title: localStorage.getItem('question_title'),
      question_description: localStorage.getItem('question_description'),
      scoreData: JSON.parse(localStorage.getItem('model_output'))
    }
  },
  computed: {
    averageScore () {
      const scores = Object.values(this.scoreData.scores).map(s => s.score)
      return (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(1)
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

.score-btn {
  margin-right: 12px;
  min-width: 55px;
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
  -webkit-user-select: none;
  -moz-user-select: none;
  user-select: none;
  touch-action: manipulation;
  height: 32px;
  padding: 0 15px;
  font-size: 11px;
  border-radius: 4px;
  color: rgba(0, 0, 0, .65);
  background-color: #fff;
  border: 1px solid #d9d9d9;
}

.rounded-box {
  margin-top: 20px;
  /* 按钮和方框的间距 */
  padding: 20px;
  /* 内边距 */
  /* background-color: #f4f4f4; 背景颜色 */
  border-radius: 10px;
  /* 圆角 */
  border: 1px solid rgb(123, 130, 255);
  /* 边框颜色 */
  min-height: 500px;
  /* 最小高度 */
  width: 330px;
  /* 固定宽度 */
}

.ant-show:hover {
  border-color: #50dec9;
  border-right-width: 1px !important;
}

.ant-show {
  max-width: 100%;
  height: auto;
  min-height: 80px;
  min-width: 100%;
  line-height: 1.5;
  vertical-align: bottom;
  transition: all .3s, height 0s;
  font-size: 16px;
  background-color: rgb(248, 248, 249);
  white-space: pre-wrap;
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
  background-color: #d9d9d9;
  background-image: none;
  border: 1px solid #d9d9d9;
}

.el-aside {
  color: #333;
}

.white-line {
  height: 16px;
  width: 100%;
}

.title {
  line-height: 1.5;
  font-weight: 500;
  font-size: 22px;
  text-align: left;
  /* 让文本左对齐 */
  line-height: 1.8;
}

.composition {
  line-height: 1;
  font-weight: 500;
  font-size: 16px;
  text-align: left;
  /* 让文本左对齐 */
  line-height: 1.8;
}
</style>
