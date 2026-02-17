<template>
  <div>

    <el-container style="height: 100%;">
      <el-header style="text-align: right; font-size: 15px">
      </el-header>
      <el-main style="flex: 1; overflow-y: auto; padding: 20px;">
        <div class="login">
          <h1>LOGIN</h1>
          <!-- {% if error_message %}
                        <p class="error">{{ error_message }}</p>
                        {% endif %} -->
          <form @submit.prevent="handleLogin">
            <input type="text" v-model="username" required placeholder="username">
            <br><br>
            <input type="password" v-model="password" required placeholder="password">
            <br><br>
            <input type="submit" value="Login">
            <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
          </form>
        </div>
      </el-main>
    </el-container>

  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'HomeView',
  data () {
    return {
      username: '',
      password: '',
      errorMessage: ''
    }
  },
  methods: {
    handleLogin () {
      axios.post('https://2e26-2409-8a3c-1c68-8e0-202f-5e02-806-fca7.ngrok-free.app/login', {
        username: this.username,
        password: this.password
      })
        .then(response => {
          if (response.data.success) {
            // 登录成功，跳转到其他页面
            localStorage.setItem('userRole', response.data.role) // admin / user
            localStorage.setItem('username', response.data.username)
            if (response.data.role === 'admin') {
              // 管理员跳转
              this.$router.push('/listening')
            } else {
              // 普通用户跳转
              this.$router.push('/speaking_1')
            }
          } else {
            // 登录失败，显示错误信息
            this.errorMessage = response.data.message
          }
        })
        .catch(error => {
          console.error(error)
          this.errorMessage = '服务器连接失败'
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

.el-aside {
  color: #333;
}

.el-main {
  display: grid;
  place-items: center;
  /* 让子元素水平+垂直居中 */
  height: 100vh;
}

.login {
  position: absolute;
  background-color: #fff;
  border-radius: 8px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
  padding: 20px;
  width: 300px;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
}

h1 {
  color: #333;
}

form {
  margin-top: 20px;
}

label {
  display: block;
  font-weight: bold;
  margin-bottom: 5px;
}

input[type="text"],
input[type="password"] {
  width: 80%;
  padding: 10px;
  margin-bottom: 10px;
  border: 1px solid #ccc;
  border-radius: 5px;
}

input[type="submit"] {
  background-color: #007BFF;
  color: #fff;
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

input[type="submit"]:hover {
  background-color: #0056b3;
}

.error {
  color: red
}
</style>
