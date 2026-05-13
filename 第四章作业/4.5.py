import re

def is_word_palindrome(s):
    """
    判断给定的英文字符串是否为回文。
    
    回文是指，正读与倒读时，其中次序完全一致的字符串。
    忽略所有非英文内容。
    
    参数:
        s (str): 输入的英文字符串。
        
    返回:
        bool: 如果是回文返回True，否则返回False。
    """
    # 使用正则表达式提取所有英文字符，忽略非英文内容
    letters = re.findall(r'[a-zA-Z]', s)
    
    # 转换为小写以忽略大小写差异
    letters = [char.lower() for char in letters]
    
    # 判断字符列表是否为回文（正序与逆序相同）
    return letters == letters[::-1]

def main():
    # 测试函数
    user_input = input("请输入一个英文字符串：")
    result = is_word_palindrome(user_input)
    
    if result:
        print("该字符串是回文。")
    else:
        print("该字符串不是回文。")

if __name__ == "__main__":
    main()