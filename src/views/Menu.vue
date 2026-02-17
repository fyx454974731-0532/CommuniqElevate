<template>
  <el-container style="height: 100vh; border: 1px solid #eee">
    <!-- 侧边栏 -->
    <el-aside style="width: 200px; background-color: rgb(238, 241, 246)">
      <div
        style="height: 60px; line-height: 60px; background-color: #8c939d; color: white; display: flex; align-items: center; justify-content: center;">
        CommuniqElevate
      </div>
      <el-menu router :default-openeds="['1']" :default-active="$route.path">
        <el-submenu index="1">
          <template slot="title">Speaking</template>
          <el-menu-item-group>
            <el-menu-item index="/speaking_1">Read Aloud</el-menu-item>
            <el-menu-item index="/speaking_2">Describe Image</el-menu-item>
            <el-menu-item index="/speaking_3" style="padding-left: 25px;">Answer Simple Question</el-menu-item>
          </el-menu-item-group>
        </el-submenu>
        <el-menu-item index="/writing">Writing</el-menu-item>
        <el-menu-item index="/reading">Reading</el-menu-item>
        <el-menu-item index="/listening">Listening</el-menu-item>
        <!-- 管理员专属菜单 -->
        <el-menu-item index="/post_question" v-if="role === 'admin'">Post Questions</el-menu-item>
        <el-menu-item index="/user_manage" v-if="role === 'admin'">User Management</el-menu-item>
      </el-menu>
    </el-aside>

    <!-- 右侧内容 -->
    <el-container>
      <el-header style="text-align: right; font-size: 15px; background-color: #B3C0D1; color: #333; display: flex; justify-content: space-between; align-items: center;">
        <span style="font-weight: bold; padding-left: 10px;">Welcome, {{ username }}</span>
        <el-button size="mini" type="danger" @click="logout">Logout</el-button>
      </el-header>
      <el-main style="flex: 1; overflow-y: auto; padding: 10px;">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script>
export default {
  name: 'MyMenu',
  data () {
    return {
      role: '', // 存储用户角色
      username: ''
    }
  },
  created () {
    // 登录后页面刷新仍保留
    this.role = localStorage.getItem('userRole') || 'user'
    this.username = localStorage.getItem('username') || 'Guest'
  },
  methods: {
    logout () {
      localStorage.removeItem('userRole')
      localStorage.removeItem('username')
      this.$router.push('/login')
    }
  }
}
</script>

<style>
.el-header {
  line-height: 60px;
}
</style>
