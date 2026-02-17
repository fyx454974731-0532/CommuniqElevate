<template>
  <div class="main-page">
    <el-container>
      <el-main style="height: auto;">
        <router-view></router-view> <!-- 用于显示当前路由的组件 -->
        <div class="iYPwfg">
          <div class="left"><img src="https://cdn.apeuni.com/public/admin/practice_assets/q_images/asq_s_ai.png"
              loading="lazy"></div>
          <div class="body">
            <div class="title">Answer Short Question<div class="SdHDivider-sc-1ne3344 hcCUnB"></div>
            </div>
            <div class="fGnBrF"></div>
            <div class="desc">You will hear a question. Please give a simple and short answer. Often just one or a few
              words is enough.
            </div>
          </div>
        </div>
        <div class="ant-divider ant-divider-horizontal" role="separator"></div>
        <div class="ant-spin-nested-loading">
          <div class="ant-spin-nested-loading">
            <div class="title">#0001 Test</div>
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
            <div class="ant-row-flex ant-row-flex-center ant-row-flex-middle"
              style="margin-left: -7px; margin-right: -7px; display: flex; gap: 50px;">
              <div style="padding-left: 7px; padding-right: 7px;" class="ant-col">
              </div>
            </div>
          </div>
          <div class="cRSlsm"></div>
          <div class="audio-body">
            <div class="text">{{ audio_text }}</div>
            <div class="cRSlsm"></div>
            <div class="button">
              <div class="SdMicrophoneButton-sc-1ux24ok cAgAxK" :class="{ 'disabled': !canRecord }"
                @click="toggleRecording"><i class="anticon custom-icon "
                  style="font-size: 30px; color: rgb(255, 255, 255) !important;"><svg viewBox="0 0 60 82" width="1em"
                    height="1em" fill="currentColor">
                    <g fill="#000" fill-rule="nonzero">
                      <path
                        d="M58.595 45.47a2.182 2.182 0 00-1.751-.041 2.25 2.25 0 00-1.263 1.181c-6.193 14.138-22.694 20.575-36.832 14.382a28.138 28.138 0 01-14.34-14.26 2.25 2.25 0 00-1.264-1.181 2.19 2.19 0 00-1.752.081 2.264 2.264 0 00-1.1 3.015 32.503 32.503 0 0027.379 19.19v9.126h-7.008a2.269 2.269 0 000 4.522h18.782a2.269 2.269 0 000-4.522h-7.089v-9.126a32.63 32.63 0 0027.38-19.312c.488-1.182 0-2.526-1.142-3.056z">
                      </path>
                      <path
                        d="M50.732 20.087C50.651 8.923 41.524-.081 30.361 0h-.57C18.627-.081 9.5 8.923 9.419 20.087v14.137a20.044 20.044 0 005.949 14.22A20.34 20.34 0 0029.79 54.31h.53a20.552 20.552 0 0014.422-5.908c3.83-3.748 5.948-8.882 5.99-14.22V20.088zm-4.604 3.83v10.307c-.081 8.678-7.13 15.645-15.808 15.564h-.57c-8.638.081-15.727-6.886-15.808-15.564V20.087c.081-8.638 7.17-15.605 15.808-15.564h.57c6.641-.04 12.59 4.115 14.912 10.349.04.081.04.163.081.244a.755.755 0 01.082.285v.041c.04.081.04.163.081.244.041.082 0 .123.041.204.078.183.133.374.163.57v.123c.04.122.04.244.082.326.122.204.163.448.203.692.09.29.117.595.082.897.049.296.076.596.081.896v4.522z">
                      </path>
                    </g>
                  </svg></i></div>
            </div>
            <div v-if="isRecording" class="recording-progress">
              <div class="recording-progress-bar" :style="{ width: recordingProgress + '%' }"></div>
            </div>
            <div class="tips"><span><i class="anticon"><svg width="1em" height="1em" fill="currentColor"
                    aria-hidden="true" focusable="false" class="">
                    <use xlink:href="#icon-info1"></use>
                  </svg></i><span></span></span></div>
          </div>
          <div class="cRSlsm"></div>
          <div class="cRSlsm"></div>
          <audio v-if="audioURL" ref="audioPlayer" :src="audioURL" controls style="display: flex; margin-top: 10px;"
            ></audio>
          <div class="cRSlsm"></div>
          <div class="cRSlsm"></div>
          <div class="cRSlsm"></div>
          <div class="ant-row-flex ant-row-flex-space-between" style="margin: -10px;">
            <div style="padding: 10px;" class="ant-col"><button @click="submitAudio" style="margin-right: 15px;" type="button"
                class="ant-btn ant-btn-primary"><span>Submit</span></button><button @click="doOver"
                style="margin-right: 15px; color: rgb(123, 130, 255); border-color: rgb(123, 130, 255); background: transparent;"
                hoverstyle="[object Object]" type="button" class="ant-btn SdButton-sc-rcrqz iMYIh"><span>Do
                  over</span></button>
            </div>
          </div>
        </div>
      </el-main>
      <el-dialog title="Ai Score" :visible.sync="dialogVisible" width="60%" @close="handleClose">
        <!-- 表格内容 -->
        <el-table :data="tableData" style="width: 100%">
          <el-table-column prop="name" label="Item Name" width="180"></el-table-column>
          <el-table-column prop="score" label="Score" width="180"></el-table-column>
          <el-table-column prop="suggestion" label="Suggestion"></el-table-column>
        </el-table>
        <div style=" display: flex;">
          <div class="desc">Total score: {{ totalScore }}, Your score: </div>
          <div class="desc" style="padding-left: 12px; color: red;">{{ yourScore }}</div>
        </div>
        <div class="ant-divider-dig" role="separator"></div>
        <div style=" display: flex;">
          <div style="font-size: 14px;text-align: left;line-height: 1.5;">{{ suggestion }}</div>
        </div>
        <!-- 弹出框按钮 -->
        <span slot="footer" class="dialog-footer">
          <el-button @click="dialogVisible = false">Close</el-button>
          <el-button type="primary" @click="handleSubmit">OK</el-button>
        </span>
      </el-dialog>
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
          <div>Please wait while we evaluate your audio...</div>
        </div>
      </el-dialog>
    </el-container>
  </div>
</template>

<script>

export default {
  name: 'HomeView',
  data () {
    return {
      dialogVisible: false, // 控制弹出框的显示与隐藏
      isRecording: false,
      mediaRecorder: null,
      audioChunks: [],
      recordingProgress: 0,
      audioURL: '',
      audioBlob: null,
      loading: false,
      totalScore: 10,
      yourScore: 0,
      audio_text: '',
      recordingDuration: 10, // 最大录音时间（秒）
      recordingInterval: null,
      canRecord: true,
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
    },
    startRecording () {
      navigator.mediaDevices.getUserMedia({ audio: true }).then(stream => {
        this.mediaRecorder = new MediaRecorder(stream)
        this.audioChunks = []

        this.mediaRecorder.ondataavailable = e => {
          if (e.data.size > 0) this.audioChunks.push(e.data)
        }

        this.mediaRecorder.onstop = () => {
          const blob = new Blob(this.audioChunks, { type: 'audio/webm; codecs=opus' })
          const audioURL = URL.createObjectURL(blob)
          this.audioURL = audioURL
          this.audioBlob = blob
          console.log('录音完成：', audioURL)
          this.audio_text = 'finished'
          this.resetRecordingProgress()
        }

        this.mediaRecorder.start()
        this.isRecording = true
        this.audio_text = 'listening'
        this.recordingProgress = 0
        this.startRecordingProgress()
      })
    },
    stopRecording () {
      if (this.mediaRecorder) {
        this.mediaRecorder.stop()
      }
      this.resetRecordingProgress()
      this.canRecord = false
    },
    toggleRecording () {
      if (!this.canRecord) return
      if (this.isRecording) {
        this.stopRecording()
      } else {
        this.startRecording()
      }
    },
    startRecordingProgress () {
      const intervalTime = 100 // 每 100ms 更新一次
      const totalSteps = (this.recordingDuration * 1000) / intervalTime
      let step = 0

      this.recordingInterval = setInterval(() => {
        step++
        this.recordingProgress = (step / totalSteps) * 100

        if (step >= totalSteps) {
          this.stopRecording() // 时间到自动停止
        }
      }, intervalTime)
    },
    resetRecordingProgress () {
      clearInterval(this.recordingInterval)
      this.recordingProgress = 0
      this.isRecording = false
    },
    doOver () {
      window.location.reload()
    },
    submitAudio () {
      if (!this.audioBlob) {
        this.$message.error('There is no recording data.')
        return
      }
      const formData = new FormData()
      formData.append('audio', this.audioBlob, 'ASQ.webm')
      formData.append('question_content', 'Carrot')
      formData.append('question_type', 'read_sentence')
      this.loading = true
      fetch('http://https://2e26-2409-8a3c-1c68-8e0-202f-5e02-806-fca7.ngrok-free.app/upload_audio', {
        method: 'POST',
        body: formData
      })
        .then(response => response.json())
        .then(data => {
          if (data.success) {
            this.$message.success(data.message)
            this.yourScore = data.result.sentence_scores.total_score * 2
            this.tableData = data.result.detail_scores
            this.suggestion = data.result.overall_comment
            console.log(data.result)
            this.open()
          } else {
            this.$message.error('Upload failed:', data.message)
          }
        })
        .catch(error => {
          this.$message.error('Request error:', error)
        })
        .finally(() => {
          this.loading = false
        })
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
.recording-progress {
  height: 8px;
  background-color: #e0e0e0;
  border-radius: 4px;
  overflow: hidden;
  margin: 10px 0;
}

.recording-progress-bar {
  height: 100%;
  background-color: #409EFF;
  width: 0%;
  transition: width 0.2s linear;
}

.el-header {
  background-color: #B3C0D1;
  color: #333;
  line-height: 60px;
}

.cAgAxK {
  width: 50px;
  height: 50px;
  line-height: 65px;
  border-radius: 50%;
  background-color: rgb(41, 210, 191);
  cursor: pointer;
  text-align: center;
  margin: 0px auto;
}

.nNiSj {
  width: 50px;
  height: 50px;
  line-height: 65px;
  border-radius: 50%;
  background-color: rgb(218, 220, 228);
  cursor: pointer;
  text-align: center;
  margin: 0px auto;
}

.audio-body .tips {
  position: absolute;
  cursor: pointer;
  right: 16px;
  bottom: 16px;
  font-size: 14px;
  color: rgb(153, 153, 153);
  text-decoration: underline;
}

.ant-btn-primary {
  color: #fff;
  background-color: #29d2bf;
  border-color: #29d2bf;
  text-shadow: 0 -1px 0 rgba(0, 0, 0, .12);
  box-shadow: 0 2px 0 rgba(0, 0, 0, .045);
}

.audio-body {
  background-color: rgb(241, 243, 244);
  padding: 16px 0px;
  position: relative;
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

.disabled {
  pointer-events: none;
  opacity: 0.5;
}
</style>
