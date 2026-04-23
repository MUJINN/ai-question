#!/usr/bin/env python3
"""
MongoDB 数据获取 Demo
从 questions 表获取前3条数据并保存为JSON文件
"""

import json
from datetime import datetime
from pymongo import MongoClient
from bson import ObjectId, Binary


def convert_mongo_doc(doc):
    """转换MongoDB文档为可JSON序列化的格式"""
    result = {}
    for key, value in doc.items():
        if isinstance(value, ObjectId):
            result[key] = str(value)
        elif isinstance(value, datetime):
            result[key] = value.isoformat()
        elif isinstance(value, Binary):
            result[key] = "<binary data>"
        elif isinstance(value, dict):
            result[key] = convert_mongo_doc(value)
        elif isinstance(value, list):
            result[key] = [convert_mongo_doc(item) if isinstance(item, dict) else item for item in value]
        else:
            result[key] = value
    return result

# MongoDB 连接配置
MONGO_URI = "mongodb://10.11.3.100:27017/dev"
DATABASE_NAME = "dev"
COLLECTION_NAME = "questions"

# 连接选项 - 直接连接模式
CONNECT_OPTIONS = {
    'directConnection': True,
    'connectTimeoutMS': 10000,
    'socketTimeoutMS': 30000,
}

def fetch_data():
    """从MongoDB获取前3条数据"""
    try:
        # 连接MongoDB
        print("正在连接MongoDB...")
        print(f"地址: {MONGO_URI}")
        client = MongoClient(MONGO_URI, **CONNECT_OPTIONS)

        # 测试连接
        client.admin.command('ping')
        print("✓ 连接成功")

        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]

        # 获取数据总数
        total = collection.count_documents({})
        print(f"✓ 集合 '{COLLECTION_NAME}' 共有 {total} 条数据")

        # 获取所有数据
        raw_data = list(collection.find())

        # 转换MongoDB类型为可JSON序列化的格式
        data = [convert_mongo_doc(doc) for doc in raw_data]

        print(f"✓ 成功获取 {len(data)} 条数据")
        return data

    except Exception as e:
        print(f"✗ 错误: {e}")
        return []
    finally:
        if 'client' in locals():
            client.close()

def save_to_json(data, filename):
    """保存数据到JSON文件"""
    output_path = f"/home/luotengzhan/small-model-train/答案生成测试/{filename}"

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✓ 数据已保存到: {output_path}")

def main():
    print("=" * 60)
    print("MongoDB 数据获取 Demo")
    print("=" * 60)
    print(f"数据库: {DATABASE_NAME}")
    print(f"集合: {COLLECTION_NAME}")
    print("-" * 60)

    # 获取数据
    data = fetch_data()

    if data:
        # 打印数据预览
        print("\n" + "=" * 60)
        print("数据预览:")
        print("=" * 60)
        for i, item in enumerate(data, 1):
            print(f"\n[记录 {i}]")
            print(json.dumps(item, ensure_ascii=False, indent=2))

        # 保存到文件
        save_to_json(data, "questions_data.json")
        print("\n" + "=" * 60)
        print("✓ 完成!")
        print("=" * 60)
    else:
        print("\n✗ 未获取到数据")

if __name__ == "__main__":
    main()
