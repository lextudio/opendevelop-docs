<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 코드를 읽고 개선하기

코드 안에서 길을 찾고, 메서드 이름을 모든 곳에서 바꾸고, 편집기가 대신 코드를 바꾸게 합니다.

IDE의 따라 하기 **코드를 읽고 개선하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. 프로그램 만들기 {#create}

C# 콘솔 프로그램을 만들고 Program.cs의 내용을 다음 줄로 바꿉니다:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. 정의로 이동하기 {#definition}

Ctrl 키를 누른 채 Console로 시작하는 줄에서 Sum을 클릭합니다. 캐럿이 메서드로 이동합니다. Ctrl+Enter 키도 똑같이 작동합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 3. 사용되는 곳 찾기 {#references}

캐럿을 items에 놓고 F12 키를 누릅니다. "검색 결과" 패널에 솔루션에서 사용된 곳이 모두 나열됩니다. 두 번 클릭하면 그곳으로 이동합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 메서드 이름 바꾸기 {#rename}

캐럿을 Sum에 놓고 Ctrl+R 키를 누른 다음 Total을 입력합니다. 솔루션의 모든 파일에서 호출하는 부분도 함께 바뀝니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 전구 사용하기 {#bulb}

캐럿을 foreach에 놓습니다. 전구가 나타납니다. 전구를 클릭하면 반복문을 for 반복문으로 바꾸는 것처럼 편집기가 대신할 수 있는 변경을 볼 수 있습니다. Ctrl+Z 키는 변경을 취소합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 6. 코드 정리하기 {#format}

줄 시작 부분의 공백을 몇 개 지우고 Ctrl+Shift+I 키를 누릅니다. 편집기가 공백을 다시 넣습니다. "도구 > 옵션 > 텍스트 편집기 > 동작 방식"에서 저장할 때마다 정리하도록 설정할 수 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 더 읽을거리 {#read-more}

- [Editing code](../../../manual/editor.md)
