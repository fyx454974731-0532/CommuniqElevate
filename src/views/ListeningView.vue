<template>
  <div class="main-page">
    <el-container>
      <el-main style="height: auto;">
        <router-view></router-view> <!-- 用于显示当前路由的组件 -->
        <div class="iYPwfg">
          <div class="left"><img src="https://cdn.apeuni.com/public/admin/practice_assets/q_images/sst_l_ai.png"
              loading="lazy"></div>
          <div class="body">
            <div class="title">Summarize Spoken Text<div class="SdHDivider-sc-1ne3344 hcCUnB"></div>
            </div>
            <div class="fGnBrF"></div>
            <div class="desc">You will hear a short report. Write a summary for a fellow student who was not present.
              You should write 50-70 words. You have 10 minutes to finish this task. Your response will be judged on the
              quality of your writing and on how well your response presents the key points presented in the lecture.
            </div>
          </div>
        </div>
        <div class="ant-divider ant-divider-horizontal" role="separator"></div>
        <div class="ant-spin-nested-loading">
          <div class="ant-spin-nested-loading">
            <div class="SdTitle-sc-n4z2nz rjyXf title">#0001 Test</div>
            <div class="ant-row-flex ant-row-flex-center ant-row-flex-middle"
              style="margin-left: -7px; margin-right: -7px; display: flex; gap: 50px;">
              <!-- <i class="anticon custom-icon " style="font-size: 40px; color: rgb(18, 211, 191);"><svg
                  viewBox="0 0 40 40" width="1em" height="1em" fill="currentColor">
                  <g fill="none" fill-rule="evenodd">
                    <g>
                      <circle cx="20" cy="20" r="20"></circle>
                      <circle stroke="#19D4BF" stroke-width="3" cx="20" cy="20" r="18.5"></circle>
                    </g>
                    <path
                      d="M27.6 18.28a2 2 0 010 3.439l-10.083 5.987a2 2 0 01-3.017-1.719V14.013a2 2 0 013.021-1.72L27.6 18.28z"
                      fill="#19D4BF" fill-rule="nonzero"></path>
                  </g>
                </svg></i> -->
                <div id="audio-player" style="width: 150px; text-align: center;">
                  <!-- SVG 播放按钮 -->
                  <svg ref="play-btn" width="40" height="40" viewBox="0 0 40 40" style="cursor: pointer;">
                    <!-- 外圈进度轨道 -->
                    <circle cx="20" cy="20" r="18.5" stroke="#eee" stroke-width="3" fill="none"/>
                    <!-- 动态进度条 -->
                    <circle ref="progress-circle" cx="20" cy="20" r="18.5" stroke="#19D4BF" stroke-width="3" fill="none"
                            stroke-dasharray="116" stroke-dashoffset="116" transform="rotate(-90 20 20)"/>
                    <!-- 播放图标（可以改成暂停图标） -->
                    <polygon ref="play-icon" points="16,14 26,20 16,26" fill="#19D4BF" />
                  </svg>

                  <!-- 音频文件 -->
                  <audio ref="audio" src="/Listening.m4a"></audio>
                </div>
              <div style="padding-left: 7px; padding-right: 7px;" class="ant-col">
                <div class="fSQYjk">
                  <!-- <div class="ant-slider-rail"></div> -->
                  <div class="ant-slider-track" style="left: 0%; right: auto; width: 3%;"></div>
                  <div class="ant-slider-step"></div>
                  <div class="ant-slider-handle" style="left: 3%; right: auto; transform: translateX(-50%);"
                    role="slider" aria-valuemin="0" aria-valuemax="100" aria-valuenow="3" aria-disabled="false"
                    tabindex="0"></div>
                  <div class="ant-slider-mark"></div>
                </div>
              </div>
            </div>
          </div>
          <div class="cRSlsm"></div>
          <textarea rows="12" spellcheck="false" class="ant-input"></textarea>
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
      <!-- 弹出框 -->
  <el-dialog title="Ai Score" :visible.sync="dialogVisible" width="60%" @close="handleClose">
    <!-- 表格内容 -->
    <el-table :data="tableData" style="width: 100%">
      <el-table-column prop="name" label="Item Name" width="180"></el-table-column>
      <el-table-column prop="score" label="Score" width="180"></el-table-column>
      <el-table-column prop="suggestion" label="Suggestion"></el-table-column>
    </el-table>
    <div style=" display: flex;">
      <div class="desc">Total score: 10, Your score: </div><div class="desc" style="padding-left: 12px; color: red;">9.8</div>
    </div>
    <div class="ant-divider-dig" role="separator"></div>
    <div style=" display: flex;">
      <div style="font-size: 14px;text-align: left;line-height: 1.5;">The lecture was mainly about dogs and humans. Firstly, the speaker talks about relationships with animals. Secondly, thespeaker says that the research found wolves become dogs, Thirdly, the speaker believes that humans collaborate withdogs., Finally, the speaker also says that human behavior influences animal behavior., in addition, this lecture is very
        useful.</div>
    </div>
    <!-- 弹出框按钮 -->
    <span slot="footer" class="dialog-footer">
      <el-button @click="dialogVisible = false">Close</el-button>
      <el-button type="primary" @click="handleSubmit">OK</el-button>
    </span>
  </el-dialog>
    </el-container>
  </div>
</template>

<script>
export default {
  data () {
    return {
      dialogVisible: false, // 控制弹出框的显示与隐藏
      tableData: [ // 表格数据
        { name: 'Content', score: '2/2', suggestion: 'Good' },
        { name: 'From', score: '2/2', suggestion: 'Good' },
        { name: 'Grammar', score: '2/2', suggestion: 'Good' }
      ]
    }
  },
  methods: {
    // 打开弹出框
    open () {
      this.dialogVisible = true
    },
    // 处理弹出框关闭事件
    handleClose () {
      console.log('弹出框关闭')
    },
    // 确定按钮的点击事件
    handleSubmit () {
      console.log('点击了确定')
      // 可以在这里进行表格数据的提交操作或其他处理
      this.dialogVisible = false // 关闭弹出框
    }
  },
  mounted () {
    const audio = this.$refs.audio
    const playBtn = this.$refs.playBtn
    const playIcon = this.$refs.playIcon
    const progressCircle = this.$refs.progressCircle

    const radius = 18.5
    const circumference = 2 * Math.PI * radius
    progressCircle.style.strokeDasharray = `${circumference}`
    progressCircle.style.strokeDashoffset = `${circumference}`

    let isPlaying = false

    function updateProgress () {
      const progress = audio.currentTime / audio.duration
      const offset = circumference * (1 - progress)
      progressCircle.style.strokeDashoffset = offset
    }

    function togglePlay () {
      if (isPlaying) {
        audio.pause()
      } else {
        audio.play()
      }
    }

    audio.addEventListener('play', () => {
      isPlaying = true
      playIcon.setAttribute('points', '14,14 14,26 26,26 26,14') // 暂停图标
    })

    audio.addEventListener('pause', () => {
      isPlaying = false
      playIcon.setAttribute('points', '16,14 26,20 16,26') // 播放图标
    })

    audio.addEventListener('timeupdate', updateProgress)
    audio.addEventListener('ended', () => {
      isPlaying = false
      playIcon.setAttribute('points', '16,14 26,20 16,26')
      progressCircle.style.strokeDashoffset = circumference
    })

    playBtn.addEventListener('click', togglePlay)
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

.desc {
  font-size: 16px;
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
.ant-divider-dig {
  display: block;
  clear: both;
  width: 100%;
  min-width: 100%;
  height: 1px;
  margin: 12px 0;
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
