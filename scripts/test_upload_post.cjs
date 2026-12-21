// Exercise the actual check path using only fake responses. No real connector is injected.
const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const root = path.resolve(__dirname, '..')
const fb = vm.runInNewContext(fs.readFileSync(path.join(root, 'work/daily/direct/facebook.js'), 'utf8'), {})
const {facebook: {profile: user, page_id: page, page: name}} = require('../config/channels.json')
async function check({id = page, reauth = false, upgrade = false, remaining = 1} = {}) {
  const calls = []
  const tools = {}
  const fake = (op, value) => {
    tools['mcp__codex_apps__upload_post_' + op] = async (args) => {
      calls.push(op)
      if (op === 'get_facebook_pages') assert.equal(args.user, user)
      return {structuredContent: {result: value}}
    }
  }
  fake('list_users', {profiles: [{username: user, social_accounts: {facebook: {reauth_required: reauth}}}]})
  fake('get_facebook_pages', {pages: [{id, name}]})
  fake('get_account_info', {success: true, api_usage: {remaining}, auto_upgrade_enabled: upgrade})
  const result = await fb(tools, 'check')
  assert.deepEqual(calls, ['list_users', 'get_facebook_pages', 'get_account_info'])
  assert.equal(result.page, page)
  return result.remaining
}
async function main() {
  assert.equal(await check(), 1)
  assert.equal(await check({remaining: 0}), 0)
  await assert.rejects(check({id: 'wrong'}), /wrong_page/)
  await assert.rejects(check({reauth: true}), /profile_not_ready/)
  await assert.rejects(check({upgrade: true}), /quota_unclear/)
  await assert.rejects(check({remaining: null}), /quota_unclear/)
  console.log('OK • 6 trường hợp Upload-Post mô phỏng, không gửi bài')
}
main().catch(() => { console.error('Lỗi kiểm thử Upload-Post ngoại tuyến'); process.exitCode = 1 })
