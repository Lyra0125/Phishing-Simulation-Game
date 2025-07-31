export default {
  app: {
    name: '钓鱼邮件识别教学游戏'
  },
  common: {
    confirm: '确认',
    cancel: '取消',
    submit: '提交',
    save: '保存',
    delete: '删除',
    edit: '编辑',
    back: '返回',
    loading: '加载中...',
    success: '成功',
    error: '错误',
    warning: '警告',
    submitLevelError: '提交关卡失败，请稍后再试'
  },
  auth: {
    login: '登录',
    register: '注册',
    logout: '退出登录',
    username: '用户名',
    password: '密码',
    email: '邮箱',
    confirmPassword: '确认密码',
    forgotPassword: '忘记密码?',
    loginSuccess: '登录成功',
    registerSuccess: '注册成功，已自动登录',
    registerFailed: '注册失败，请稍后再试',
    logoutSuccess: '退出成功',
    confirmLogout: '确定要退出登录吗？',
    noAccount: '已有账号？',
    registerNow: '立即注册',
    enterUsername: '请输入用户名',
    enterPassword: '请输入密码',
    usernameRequired: '请输入用户名',
    passwordRequired: '请输入密码',
    emailRequired: '请输入邮箱地址',
    emailInvalid: '请输入正确的邮箱地址',
    confirmPasswordRequired: '请再次输入密码',
    passwordsDoNotMatch: '两次输入密码不一致',
    usernameLength: '用户名长度应为3-20个字符',
    passwordLength: '密码长度应为6-20个字符',
    loginFailed: '登录失败，请稍后再试'
  },
  game: {
    start: '开始游戏',
    level: '关卡',
    score: '得分',
    nextLevel: '下一关',
    restartLevel: '重新开始',
    completeLevel: '完成本关',
    exitGame: '退出游戏',
    inbox: '收件箱',
    trash: '垃圾桶',
    markAsPhishing: '标记为钓鱼邮件',
    returnToInbox: '返回收件箱',
    summary: '查看总结'
  },
  email: {
    sender: '发件人',
    recipient: '收件人',
    subject: '主题',
    content: '内容',
    receivedTime: '接收时间',
    phishingClue: '钓鱼线索',
    isPhishing: '是钓鱼邮件'
  },
  admin: {
    dashboard: '管理后台',
    users: '用户管理',
    levels: '关卡管理',
    emails: '邮件管理',
    statistics: '统计数据',
    createLevel: '创建关卡',
    editLevel: '编辑关卡',
    createEmail: '创建邮件',
    editEmail: '编辑邮件'
  },
  levelResult: {
    title: '关卡结果',
    score: '得分',
    correct: '正确',
    incorrect: '错误',
    trickSummary: '骗术总结'
  },
  navbar: {
    language: '语言',
    chinese: '中文',
    english: '英文'
  },
  start: {
    title: '火眼金睛 - 钓鱼邮件大挑战',
    subtitle: '提升您的网络安全意识，学会识别钓鱼邮件',
    description1: '在这个充满网络威胁的时代，钓鱼邮件是最常见的网络攻击方式之一。通过本游戏，您将学习如何识别各种类型的钓鱼邮件，保护自己免受网络诈骗的侵害。',
    description2: '游戏规则简单：阅读邮件，判断是否为钓鱼邮件。如果您认为是钓鱼邮件，将其拖入垃圾桶；如果是正常邮件，则保留在收件箱中。',
    startChallenge: '开始挑战',
    i18nDemo: '查看国际化演示'
  },
  levelSelect: {
    title: '选择挑战关卡',
    noLevels: '暂无关卡',
    startChallenge: '开始挑战',
    fetchError: '获取关卡失败，请稍后再试',
    levels: {
      1: {
        name: '初级挑战',
        description: '学习识别具有明显特征的钓鱼邮件。'
      },
      2: {
        name: '中级挑战',
        description: '识别伪装得更好的钓鱼邮件。'
      },
      3: {
        name: '高级挑战',
        description: '面对模仿得很沙雕的钓鱼邮件。'
      },
      4: {
        name: '专家挑战',
        description: '识别最顶级的，以假乱真的钓鱼攻击。'
      },
      5: {
        name: '社交媒体钓鱼挑战',
        description: '识别针对社交媒体和流行应用的钓鱼攻击。'
      }
    }
  },
  gameplay: {
    taskPrompt: '游戏任务',
    operationTip: '操作提示',
    dragTip: '您可以拖拽邮件到垃圾桶，或者点击邮件后使用删除按钮将可疑邮件移入垃圾桶',
    dragTipTrash: '您可以拖拽邮件到收件箱，或者点击邮件后使用恢复按钮将邮件恢复到收件箱',
    tutorial: {
      title: '邮件拖拽功能',
      description1: '在本游戏中，您可以通过拖拽方式将可疑邮件移至垃圾桶，或将误删的邮件恢复到收件箱。',
      description2: '请尝试点击并拖动邮件至对应的文件夹。',
      dontShowAgain: '不再显示',
      iKnow: '我知道了'
    },
    sidebar: {
      currentUser: '当前用户',
      favorites: '收藏夹',
      folders: '文件夹',
      starred: '已加星标',
      sent: '已发送',
      drafts: '草稿',
      archive: '存档',
      dropZone: '可拖放区域'
    },
    emailActions: {
      refresh: '刷新',
      sort: '排序',
      more: '更多操作',
      reply: '回复',
      forward: '转发',
      restore: '恢复邮件',
      delete: '移至垃圾桶',
      clickToRestore: '点击恢复',
      clickToDelete: '点击删除'
    },
    emailDates: {
      today: '今天',
      yesterday: '昨天',
      monday: '周一',
      tuesday: '周二',
      june12: '6月12日',
      june10: '6月10日'
    },
    me: '我',
    selectEmailToView: '请选择一封邮件查看内容',
    emptyInbox: '收件箱为空',
    emptyTrash: '垃圾桶为空',
    confirmExit: '确定要退出当前游戏吗？您的进度将不会保存。',
    confirmSubmit: '确定要提交本关判断结果吗？',
    fetchLevelError: '获取关卡数据失败，请稍后再试',
    allEmailsMessage: '请确认所有邮件都已被判断（移入垃圾桶或保留在收件箱）',
    submitSuccess: '成功提交判断结果',
    emailMovedToTrash: '邮件已移至垃圾桶',
    emailRestored: '邮件已恢复至收件箱',
    selectEmailWarning: '请先选择一封邮件',
    markAsPhishingConfirm: '确定要将选中的邮件标记为钓鱼邮件吗？它将被移入垃圾桶。',
    markAsPhishingTitle: '标记钓鱼邮件',
    toolbar: {
      home: '主页',
      view: '查看',
      help: '帮助',
      newEmail: '新邮件',
      archive: '存档'
    }
  }
} 