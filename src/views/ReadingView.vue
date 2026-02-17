<template>
  <div class="main-page">
    <el-container>
      <el-main>
        <div class="iYPwfg">
          <div class="left">
            <img
              src="https://cdn.apeuni.com/public/admin/practice_assets/q_images/ro_r_v2.png"
              loading="lazy"
            />
          </div>
          <div class="body">
            <div class="title">
              Re-order Paragraphs
              <div class="SdHDivider-sc-1ne3344 hcCUnB"></div>
            </div>
            <div class="desc">
              The text boxes in the left panel have been placed in a random order. Restore the original order by dragging the text boxes from the left panel to the right panel.
            </div>
          </div>
        </div>

        <div class="ant-divider ant-divider-horizontal" role="separator"></div>

        <div class="title">#0001 Test</div>

        <div class="ReOrderParagraphs__Wrapper">
          <draggable
            v-model="paragraphs"
            group="paragraphs"
            handle=".drag-handle"
            animation="300"
            class="drag-container"
          >
            <transition-group>
              <div
                v-for="(para, index) in paragraphs"
                :key="para.id"
                class="question-card drag-handle"
              >
                <span style="margin-right: 5px;">{{ index + 1 }})</span>
                <span v-html="para.text"></span>
              </div>
            </transition-group>
          </draggable>
        </div>

        <div class="button-group">
          <button class="ant-btn ant-btn-primary" @click="submitAnswer">
            <span>Submit</span>
          </button>
          <button class="ant-btn ant-btn-default" @click="shuffle">
            <span>Do over</span>
          </button>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import draggable from 'vuedraggable'

export default {
  name: 'HomeView',
  components: { draggable },
  data () {
    return {
      originalOrder: [
        {
          id: 2,
          text:
            'When a candle burns, the flame heats the nearby air and starts to rise.'
        },
        {
          id: 4,
          text:
            'As this warm air moves upward, cooler air and oxygen rush in at the bottom of the flame to replace it.'
        },
        {
          id: 1,
          text:
            'When that cooler air is heated, it too rises up and is replaced by cooler air at the base of the flame.'
        },
        {
          id: 3,
          text:
            'This creates a continual cycle of upward moving air around the flame (a convection current), which gives the flame its elongated or teardrop shape.'
        }
      ],
      paragraphs: []
    }
  },
  created () {
    this.shuffle()
  },
  methods: {
    shuffle () {
      this.paragraphs = this.originalOrder
        .slice()
        .sort(() => Math.random() - 0.5)
    },
    submitAnswer () {
      const correct = this.paragraphs.every(
        (p, i) => p.id === this.originalOrder[i].id
      )
      if (correct) {
        alert('Correct order! Well done.')
      } else {
        alert('Incorrect order. Try again.')
      }
    }
  }
}
</script>

<style scoped>
.iYPwfg {
  display: flex;
  flex-direction: row;
  justify-content: flex-start;
  align-items: flex-start;
  margin-bottom: 20px;
}

.iYPwfg .left {
  margin-right: 20px;
}

.iYPwfg .left img {
  width: 120px;
  height: 120px;
}

.iYPwfg .body .title {
  font-weight: 500;
  font-size: 22px;
  margin-bottom: 10px;
}

.iYPwfg .body .desc {
  font-size: 16px;
  line-height: 1.8;
}

.title {
  font-weight: 500;
  font-size: 22px;
  margin: 20px 0;
}

.ReOrderParagraphs__Wrapper {
  margin-top: 20px;
}

.drag-container {
  display: flex;
  flex-direction: column;
}

.question-card {
  border: 1px dashed gray;
  padding: 1.5rem 2rem;
  margin-bottom: 1.5rem;
  background-color: white;
  cursor: move;
  overflow-wrap: break-word;
  opacity: 1;
  font-size: 16px;
  border-radius: 8px;
}

.button-group {
  margin-top: 20px;
}

.ant-btn {
  height: 36px;
  padding: 0 20px;
  margin-right: 10px;
  font-size: 14px;
  border-radius: 6px;
  cursor: pointer;
}

.ant-btn-primary {
  color: #fff;
  background-color: #29d2bf;
  border-color: #29d2bf;
}

.ant-btn-default {
  color: #29d2bf;
  background: transparent;
  border: 1px solid #29d2bf;
}
</style>
