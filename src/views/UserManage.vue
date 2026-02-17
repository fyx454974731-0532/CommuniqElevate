<template>
  <div class="submit-page">
    <el-container>
      <el-main style="height: auto;">
        <div class="title">Create New User</div>
        <div class="form-container">
          <el-form :model="form" ref="formRef" label-width="200px" label-position="left">
            <el-form-item label="User ID"
              :rules="[{ required: true, message: 'Please input the User ID', trigger: 'blur' }]">
              <el-input v-model="form.userId" placeholder="Enter the User ID"></el-input>
            </el-form-item>
            <el-form-item label="User Password"
              :rules="[{ required: true, message: 'Please input the User Password', trigger: 'blur' }]">
              <el-input v-model="form.userPassword" placeholder="Enter the User Password"></el-input>
            </el-form-item>
            <el-form-item label="Question Type"
              :rules="[{ required: true, message: 'Please select the User type', trigger: 'change' }]">
              <el-select v-model="form.type" placeholder="Select the User type">
                <el-option label="student" value="student"></el-option>
                <el-option label="admin" value="admin"></el-option>
              </el-select>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="submitForm" style="max-width: 200px;">Submit</el-button>
              <p v-if="errorMessage" class="info">{{ errorMessage }}</p>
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
  name: 'SubmitInfo',
  data () {
    return {
      form: {
        userId: '',
        userPassword: '',
        type: ''
      },
      errorMessage: ''
    }
  },
  methods: {
    submitForm () {
      this.$refs.formRef.validate(valid => {
        if (valid) {
          axios.post('https://2e26-2409-8a3c-1c68-8e0-202f-5e02-806-fca7.ngrok-free.app/create_new_user', {
            userId: this.form.userId,
            userPassword: this.form.userPassword,
            type: this.form.type
          })
            .then(response => {
              this.errorMessage = response.data.message
            })
            .catch(error => {
              console.error(error)
              this.errorMessage = '服务器连接失败'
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
