<template>
  <div class="submit-page">
    <el-container>
      <el-main style="height: auto;">
        <div class="title">Submit New Question</div>
        <div class="form-container">
          <el-form :model="form" ref="formRef" label-width="200px" label-position="left">
            <el-form-item label="Question Type"
              :rules="[{ required: true, message: 'Please select the question type', trigger: 'change' }]">
              <el-select v-model="form.type" placeholder="Select the question type">
                <el-option label="RA" value="RA"></el-option>
                <el-option label="DIV" value="DIV"></el-option>
                <el-option label="ASQ" value="ASQ"></el-option>
                <el-option label="LISTENING" value="LISTENING"></el-option>
                <el-option label="READING" value="READING"></el-option>
                <el-option label="WRITING" value="true-false"></el-option>
              </el-select>
            </el-form-item>
            <el-form-item label="Question Title"
              :rules="[{ required: true, message: 'Please input the question title', trigger: 'blur' }]">
              <el-input v-model="form.title" placeholder="Enter the question title"></el-input>
            </el-form-item>
            <el-form-item label="Question Description"
              :rules="[{ required: true, message: 'Please input the question description', trigger: 'blur' }]">
              <el-input type="textarea" v-model="form.description" placeholder="Enter the question description"
                rows="6"></el-input>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="submitForm">Submit</el-button>
            </el-form-item>
          </el-form>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script>
import axios from 'axios'
export default {
  name: 'SubmitQuestion',
  data () {
    return {
      form: {
        title: '',
        description: '',
        type: ''
      }
    }
  },
  methods: {
    submitForm () {
      this.$refs.formRef.validate(valid => {
        if (valid) {
          axios.post('https://2e26-2409-8a3c-1c68-8e0-202f-5e02-806-fca7.ngrok-free.app/post_question', {
            title: this.form.title,
            description: this.form.description,
            type: this.form.type
          })
            .then(response => {
              if (response.data.success) {
                this.$message.success(response.data.message)
              } else {
                this.$message.error(response.data.message)
              }
            })
            .catch(error => {
              console.error(error)
              this.$message.error('服务器连接失败')
            })
        } else {
          this.$message.error('Please fill in the required fields.')
        }
      })
    }
  }
}
</script>

<style scoped>
.submit-page {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 20px;
}

.form-container {
  background-color: #fff;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.el-form-item {
  margin-bottom: 20px;
}

.el-button {
  width: 100%;
  font-size: 16px;
  padding: 10px;
}

.el-input {
  width: 100%;
}

.el-select {
  width: 100%;
}
</style>
