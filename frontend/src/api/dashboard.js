import request from '../utils/request'

// 获取亲本列表
export const getParentsApi = () => {
  return request({
    url: '/cod/parents',
    method: 'get'
  })
}

// 鱼苗追溯
export const getTraceApi = (fryCode) => {
  return request({
    url: `/cod/trace/${fryCode}`,
    method: 'get'
  })
}

// 生长曲线
export const getGrowthApi = (fryId) => {
  return request({
    url: `/cod/growth/${fryId}`,
    method: 'get'
  })
}

// 连通性测试
export const testApi = () => {
  return request({
    url: '/hello',
    method: 'get'
  })
}