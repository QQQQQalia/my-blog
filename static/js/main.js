// 等待 DOM 加载完成
document.addEventListener('DOMContentLoaded', function () {

  const form = document.getElementById('article-form');
  if (!form) return; // 不在管理页面则退出

  form.addEventListener('submit', async function (e) {
    e.preventDefault();

    const title   = document.getElementById('title').value.trim();
    const summary = document.getElementById('summary').value.trim();
    const content = document.getElementById('content').value.trim();
    const tagsRaw = document.getElementById('tags').value.trim();

    // 将逗号分隔的标签字符串转为数组，过滤空项
    const tags = tagsRaw
      ? tagsRaw.split(',').map(t => t.trim()).filter(Boolean)
      : [];

    const messageEl = document.getElementById('message');
    const submitBtn = form.querySelector('.btn-submit');

    // 禁用按钮，防止重复提交
    submitBtn.disabled = true;
    submitBtn.textContent = '发布中...';
    messageEl.className = 'message hidden';

    try {
      const res = await fetch('/api/add_article', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, summary, tags, content })
      });

      const result = await res.json();

      if (result.success) {
        // 显示成功提示
        messageEl.className = 'message success';
        messageEl.textContent = `发布成功！2 秒后跳转到首页...`;

        form.reset();

        // 2 秒后跳转首页
        setTimeout(() => { window.location.href = '/'; }, 2000);
      } else {
        throw new Error(result.error || '发布失败');
      }
    } catch (err) {
      messageEl.className = 'message error';
      messageEl.textContent = `发布失败：${err.message}，请重试。`;
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = '发布文章';
    }
  });

});
