---
title: Bake 标准库函数
---

# Bake 标准库函数

<!---MARKER_STDLIB_START-->

| 名称                                                | 描述                                                                                                                                                                                                                                          |
|:----------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`absolute`](#absolute)                             | 如果给定的数字是负数,则返回其正数等价物,否则返回给定的数字不变。                                                                                                                               |
| [`add`](#add)                                       | 返回两个给定数字的和。                                                                                                                                                                                                            |
| [`and`](#and)                                       | 对给定的布尔值应用逻辑 AND 操作。                                                                                                                                                                                                       |
| [`base64decode`](#base64decode)                     | 解码包含 base64 序列的字符串。                                                                                                                                                                                                       |
| [`base64encode`](#base64encode)                     | 将字符串编码为 base64 序列。                                                                                                                                                                                                               |
| [`basename`](#basename)                             | 返回路径的最后一个元素。                                                                                                                                                                                                                  |
| [`bcrypt`](#bcrypt)                                 | 使用 Blowfish 密码计算给定字符串的哈希值。                                                                                                                                                                                                       |
| [`byteslen`](#byteslen)                             | 返回给定缓冲区中的总字节数。                                                                                                                                                                                                               |
| [`bytesslice`](#bytesslice)                         | 从给定缓冲区提取子切片。                                                                                                                                                                                                           |
| [`can`](#can)                                       | 尝试评估第一个参数中给定的表达式。                                                                                                                                                                                                        |
| [`ceil`](#ceil)                                     | 返回大于或等于给定值的最小整数。                                                                                                                                                                  |
| [`chomp`](#chomp)                                   | 从给定字符串的末尾删除一个或多个换行符。                                                                                                                                                                             |
| [`chunklist`](#chunklist)                           | 将单个列表拆分为多个列表,每个列表最多包含给定数量的元素。                                                                                                                                                                        |
| [`cidrhost`](#cidrhost)                             | 在给定的 IP 网络地址前缀内计算完整的主机 IP 地址。                                                                                                                                                                                                          |
| [`cidrnetmask`](#cidrnetmask)                       | 将以 CIDR 表示法给出的 IPv4 地址前缀转换为子网掩码地址。                                                                                                                                                                                   |
| [`cidrsubnet`](#cidrsubnet)                         | 在给定的 IP 网络地址前缀内计算子网地址。                                                                                                                                                                                                |
| [`cidrsubnets`](#cidrsubnets)                       | 一次计算多个连续的子网地址,而不仅仅是单个子网扩展。                                                                                                                                                    |
| [`coalesce`](#coalesce)                             | 返回不为 null 的给定参数中的第一个,如果没有非 null 参数则引发错误。                                                                                                                                     |
| [`coalescelist`](#coalescelist)                     | 返回长度大于零的给定序列中的第一个。                                                                                                                                                                                                        |
| [`compact`](#compact)                               | 从给定的字符串列表中删除所有空字符串元素。                                                                                                                                                                                                    |
| [`concat`](#concat)                                 | 将所有给定的列表或元组连接成单个序列,保留输入顺序。                                                                                                                                           |
| [`contains`](#contains)                             | 如果给定值是给定列表、元组或集合中的值,则返回 true,否则返回 false。                                                                                                                                                                     |
| [`convert`](#convert)                               | 使用 HCL 的 customdecode 扩展将值转换为指定的类型约束,以支持类型表达式。                                                                                                                                     |
| [`csvdecode`](#csvdecode)                           | 将给定字符串解析为逗号分隔值(由 RFC 4180 定义),并返回表示数据表的对象映射,使用第一行作为标题行来定义对象属性。                                         |
| [`dirname`](#dirname)                               | 返回路径的目录。                                                                                                                                                                                                                     |
| [`distinct`](#distinct)                             | 从给定列表中删除任何重复值,保留剩余元素的顺序。                                                                                                                                                        |
| [`divide`](#divide)                                 | 将第一个给定数字除以第二个。                                                                                                                                                                                                        |
| [`element`](#element)                               | 从给定列表或元组返回具有给定索引的元素,如果给定索引大于元素数量,则对给定索引应用模运算。                                                                 |
| [`equal`](#equal)                                   | 如果两个给定值相等则返回 true,否则返回 false。                                                                                                                                                                                  |
| [`flatten`](#flatten)                               | 通过用所有嵌套元素连接在一起的扁平化元组替换本身是序列的任何给定元素,将列表、集合或元组值转换为元组。                                                        |
| [`floor`](#floor)                                   | 返回小于或等于给定值的最大整数。                                                                                                                                                                     |
| [`format`](#format)                                 | 通过将格式化动词应用于一系列参数来构造字符串,使用类似于 C 函数"printf"的语法。                                                                                                                      |
| [`formatdate`](#formatdate)                         | 已弃用:请改用 formattimestamp。将 RFC 3339 语法中给出的时间戳格式化为格式字符串中描述的另一个面向机器的时间语法中的另一个时间戳。                                                          |
| [`formatlist`](#formatlist)                         | 通过将格式化动词应用于一系列参数来构造字符串列表,使用类似于 C 函数"printf"的语法。                                                                                                                             |
| [`formattimestamp`](#formattimestamp)               | 将 RFC 3339 语法中的时间戳字符串或 unix 时间戳整数格式化为格式字符串中描述的另一个面向机器的时间语法中的另一个时间戳。特殊格式字符串"X"返回以秒为单位的 unix 时间戳。 |
| [`greaterthan`](#greaterthan)                       | 当且仅当第二个数字大于第一个数字时返回 true。                                                                                                                                                                                             |
| [`greaterthanorequalto`](#greaterthanorequalto)     | 当且仅当第二个数字大于或等于第一个数字时返回 true。                                                                                                                                                                                 |
| [`hasindex`](#hasindex)                             | 如果给定集合可以使用给定键进行索引而不产生错误,则返回 true,否则返回 false。                                                                                                                            |
| [`homedir`](#homedir)                               | 返回当前用户的主目录。                                                                                                                                                                                                           |
| [`indent`](#indent)                                 | 在给定字符串中的每个换行符后添加给定数量的空格。                                                                                                                                                                                                      |
| [`index`](#index)                                   | 从给定集合返回具有给定键的元素,如果没有这样的元素则引发错误。                                                                                                                                    |
| [`indexof`](#indexof)                               | 在列表中查找给定值的元素索引。                                                                                                                                                                                                 |
| [`int`](#int)                                       | 丢弃给定数字的任何小数部分。                                                                                                                                                                                                 |
| [`join`](#join)                                     | 用分隔符连接所有给定列表的元素,生成单个字符串。                                                                                                                                                   |
| [`jsondecode`](#jsondecode)                         | 将给定字符串解析为 JSON,并返回与 JSON 文档描述的内容对应的值。                                                                                                                               |
| [`jsonencode`](#jsonencode)                         | 返回包含给定值的 JSON 表示的字符串。                                                                                                                                                                                                |
| [`keys`](#keys)                                     | 返回给定映射的键列表,按字典顺序排列。                                                                                                                                                                                                |
| [`length`](#length)                                 | 返回给定集合中的元素数。                                                                                                                                                                                              |
| [`lessthan`](#lessthan)                             | 当且仅当第二个数字小于第一个数字时返回 true。                                                                                                                                                                                                |
| [`lessthanorequalto`](#lessthanorequalto)           | 当且仅当第二个数字小于或等于第一个数字时返回 true。                                                                                                                                                                                    |
| [`log`](#log)                                       | 返回给定数字在给定基数中的对数。                                                                                                                                                                                                         |
| [`lookup`](#lookup)                                 | 从给定映射返回具有给定键的元素的值,如果没有这样的元素则返回默认值。                                                                                                                                    |
| [`lower`](#lower)                                   | 返回给定字符串,所有 Unicode 字母都转换为其小写等价物。                                                                                                                                         |
| [`max`](#max)                                       | 返回所有给定数字中数值最大的。                                                                                                                                                                                                        |
| [`md5`](#md5)                                       | 计算给定字符串的 MD5 哈希值并用十六进制数字编码。                                                                                                                                                                                      |
| [`merge`](#merge)                                   | 将所有给定映射的所有元素合并到单个映射中,或将给定对象的属性合并到单个对象中。                                                                                                                         |
| [`min`](#min)                                       | 返回所有给定数字中数值最小的。                                                                                                                                                                                                        |
| [`modulo`](#modulo)                                 | 将第一个给定数字除以第二个,然后返回余数。                                                                                                                                                                                         |
| [`multiply`](#multiply)                             | 返回两个给定数字的乘积。                                                                                                                                                                                                        |
| [`negate`](#negate)                                 | 将给定数字乘以 -1。                                                                                                                                                                                                   |
| [`not`](#not)                                       | 对给定布尔值应用逻辑 NOT 操作。                                                                                                                                                                                                        |
| [`notequal`](#notequal)                             | 如果两个给定值相等则返回 false,否则返回 true。                                                                                                                                                                                  |
| [`or`](#or)                                         | 对给定布尔值应用逻辑 OR 操作。                                                                                                                                                                                                        |
| [`parseint`](#parseint)                             | 将给定字符串解析为给定基数的数字,如果字符串包含无效字符则引发错误。                                                                                                                                 |
| [`pow`](#pow)                                       | 返回给定数字的给定幂次方(幂运算)。                                                                                                                                                                                                 |
| [`range`](#range)                                   | 返回在特定范围内均匀分布的数字列表。                                                                                                                                                                                                     |
| [`regex`](#regex)                                   | 将给定的正则表达式模式应用于给定的字符串,并返回有关单个匹配的信息,如果没有匹配则引发错误。                                                                                              |
| [`regex_replace`](#regex_replace)                   | 将给定的正则表达式模式应用于给定的字符串,并用给定的替换字符串替换所有匹配项。                                                                                                                         |
| [`regexall`](#regexall)                             | 将给定的正则表达式模式应用于给定的字符串,并返回有关所有非重叠匹配的信息列表,如果没有匹配则返回空列表。                                                                      |
| [`replace`](#replace)                               | 将给定字符串中给定子字符串的所有实例替换为给定的替换字符串。                                                                                                                                 |
| [`reverse`](#reverse)                               | 返回给定字符串,其所有 Unicode 字符以相反的顺序排列。                                                                                                                                                                                        |
| [`reverselist`](#reverselist)                       | 返回给定列表,其元素以相反的顺序排列。                                                                                                                                                                                           |
| [`rsadecrypt`](#rsadecrypt)                         | 解密 RSA 加密的密文。                                                                                                                                                                                                                |
| [`sanitize`](#sanitize)                             | 将所有非字母数字字符替换为下划线,仅保留对 Bake 目标名称有效的字符。                                                                                                                           |
| [`semvercmp`](#semvercmp)                           | 如果版本满足约束,则返回 true。                                                                                                                                                                                                      |
| [`sethaselement`](#sethaselement)                   | 如果给定集合包含给定元素,则返回 true,否则返回 false。                                                                                                                                                                        |
| [`setintersection`](#setintersection)               | 返回所有给定集合的交集。                                                                                                                                                                                                          |
| [`setproduct`](#setproduct)                         | 计算两个或多个集合的笛卡尔积。                                                                                                                                                                                                |
| [`setsubtract`](#setsubtract)                       | 返回两个给定集合的相对补集。                                                                                                                                                                                               |
| [`setsymmetricdifference`](#setsymmetricdifference) | 返回两个给定集合的对称差。                                                                                                                                                                                              |
| [`setunion`](#setunion)                             | 返回所有给定集合的并集。                                                                                                                                                                                                 |
| [`sha1`](#sha1)                                     | 计算给定字符串的 SHA1 哈希值并用十六进制数字编码。                                                                                                                                                                                     |
| [`sha256`](#sha256)                                 | 计算给定字符串的 SHA256 哈希值并用十六进制数字编码。                                                                                                                                                                                   |
| [`sha512`](#sha512)                                 | 计算给定字符串的 SHA512 哈希值并用十六进制数字编码。                                                                                                                                                                                   |
| [`signum`](#signum)                                 | 如果给定数字为零则返回 0,如果给定数字为正则返回 1,如果给定数字为负则返回 -1。                                                                                                                     |
| [`slice`](#slice)                                   | 提取给定列表或元组值的子切片。                                                                                                                                                                                                |
| [`sort`](#sort)                                     | 对给定列表的元素应用字典排序。                                                                                                                                                                                                      |
| [`split`](#split)                                   | 通过在给定分隔符子字符串的所有实例处拆分给定字符串来生成一个或多个字符串的列表。                                                                                                                                |
| [`strlen`](#strlen)                                 | 返回给定字符串中 Unicode 字符(技术上:字形集群)的数量。                                                                                                                                       |
| [`substr`](#substr)                                 | 从给定字符串提取子字符串。                                                                                                                                                                                                          |
| [`subtract`](#subtract)                             | 返回两个给定数字的差。                                                                                                                                                                                                |
| [`timeadd`](#timeadd)                               | 将给定持续时间字符串表示的持续时间添加到给定的 RFC 3339 时间戳字符串,返回另一个 RFC 3339 时间戳。                                                                                                             |
| [`timestamp`](#timestamp)                           | 返回当前日期和时间的字符串表示。                                                                                                                                                                                        |
| [`title`](#title)                                   | 将每个非字母和非数字字符后的一个字母替换为其大写等价物。                                                                                                                                     |
| [`trim`](#trim)                                     | 从给定字符串的开头和结尾删除"cutset"中字符的连续序列。                                                                                                                                  |
| [`trimprefix`](#trimprefix)                         | 从给定字符串的开头删除给定前缀(如果存在)。                                                                                                                                                                             |
| [`trimspace`](#trimspace)                           | 从给定字符串的开头和结尾删除任何连续的空格字符(由 Unicode 定义)。                                                                                                                         |
| [`trimsuffix`](#trimsuffix)                         | 从给定字符串的开头删除给定后缀(如果存在)。                                                                                                                                                                             |
| [`try`](#try)                                       | 可变参数函数,尝试按顺序评估其所有参数,直到一个成功,在这种情况下它返回该结果,如果它们都不成功则返回错误。                                                                      |
| [`unixtimestampparse`](#unixtimestampparse)         | 给定 unix 时间戳整数,将解析并返回该日期和时间的对象表示。unix 时间戳是自 1970 年 1 月 1 日 UTC 以来经过的秒数。                                                                   |
| [`upper`](#upper)                                   | 返回给定字符串,所有 Unicode 字母都转换为其大写等价物。                                                                                                                                         |
| [`urlencode`](#urlencode)                           | 对给定字符串应用 URL 编码。                                                                                                                                                                                                              |
| [`uuidv4`](#uuidv4)                                 | 以标准十六进制字符串格式生成并返回类型 4 UUID。                                                                                                                                                                       |
| [`uuidv5`](#uuidv5)                                 | 以标准十六进制字符串格式生成并返回类型 5 UUID。                                                                                                                                                                       |
| [`values`](#values)                                 | 返回给定映射的元素值,或给定对象的属性值,按键或属性名称的字典顺序排列。                                                                                                       |
| [`zipmap`](#zipmap)                                 | 从键列表和相应的值列表构造映射,两者的长度必须相同。                                                                                                                                      |


<!---MARKER_STDLIB_END-->

## `absolute`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    val = "${absolute(-42)}" # => 42
  }
}
```

## `add`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${add(123, 1)}" # => 124
  }
}
```

## `and`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${and(true, false)}" # => false
  }
}
```

## `base64decode`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    decoded = "${base64decode("SGVsbG8=")}" # => "Hello"
  }
}
```

## `base64encode`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    encoded = "${base64encode("Hello")}" # => "SGVsbG8="
  }
}
```

## `basename`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    file = "${basename("/usr/local/bin/docker")}" # => "docker"
  }
}
```

## `bcrypt`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    hash = "${bcrypt("mypassword")}" # => "$2a$10$..."
  }
}
```

## `byteslen`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    length = "${byteslen("Docker")}" # => 6
  }
}
```

## `bytesslice`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    part = "${bytesslice("Docker", 0, 3)}" # => "Doc"
  }
}
```

## `can`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    safe = "${can(parseint("123", 10))}" # => true
  }
}
```

## `ceil`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    rounded = "${ceil(3.14)}" # => 4"
  }
}
```

## `chomp`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${chomp("Hello\n\n")}" # => "Hello"
  }
}
```

## `chunklist`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${chunklist([1,2,3,4,5], 2)}"     # => [[1,2],[3,4],[5]]
  }
}
```

## `cidrhost`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${cidrhost("10.0.0.0/16", 5)}"   # => "10.0.0.5"
  }
}
```

## `cidrnetmask`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    mask = "${cidrnetmask("10.0.0.0/16")}"     # => "255.255.0.0"
  }
}
```

## `cidrsubnet`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    subnet = "${cidrsubnet("10.0.0.0/16", 4, 2)}" # => "10.0.32.0/20"
  }
}
```

## `cidrsubnets`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    subs = "${cidrsubnets("10.0.0.0/16", 4, 4)}" # => ["10.0.0.0/20","10.0.16.0/20",...]
  }
}
```

## `coalesce`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    first = "${coalesce(null, "", "docker")}"  # => "docker"
  }
}
```

## `coalescelist`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    first = "${coalescelist([], [1,2], [3])}" # => [1,2]
  }
}
```

## `compact`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    list = "${compact(["a", "", "b", ""])}" # => ["a","b"]
  }
}
```

## `concat`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    list = "${concat([1,2],[3,4])}" # => [1,2,3,4]
  }
}
```

## `contains`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    check = "${contains([1,2,3], 2)}" # => true
  }
}
```

## `convert`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${convert("42", number)}" # => 42
  }
}
```

## `csvdecode`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    data = "${csvdecode("name,age\nAlice,30\nBob,40")}" # => [{"name":"Alice","age":"30"},{"name":"Bob","age":"40"}]
  }
}
```

## `dirname`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    dir = "${dirname("/usr/local/bin/docker")}" # => "/usr/local/bin"
  }
}
```

## `distinct`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${distinct([1,2,2,3,3,3])}" # => [1,2,3]
  }
}
```

## `divide`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${divide(10, 2)}" # => 5
  }
}
```

## `element`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    val = "${element(["a","b","c"], 1)}" # => "b"
  }
}
```

## `equal`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    check = "${equal(2, 2)}" # => true
  }
}
```

## `flatten`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    flat = "${flatten([[1,2],[3,4],[5]])}" # => [1,2,3,4,5]
  }
}
```

## `floor`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${floor(3.99)}" # => 3
  }
}
```

## `format`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${format("Hello, %s!", "World")}" # => "Hello, World!"
  }
}
```

## `formatdate`

> [!WARNING]
> 已弃用:请改用 `formattimestamp`。`formatdate` 仅接受 RFC3339 时间戳字符串。

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    date = "${formatdate("YYYY-MM-DD", "2025-09-16T12:00:00Z")}" # => "2025-09-16"
  }
}
```

## `formattimestamp`

格式化 RFC3339 时间戳字符串或 unix 时间戳整数。
特殊格式 `X` 返回以秒为单位的 unix 时间戳。

```hcl
# docker-bake.hcl
variable "SOURCE_DATE_EPOCH" {
  type    = number
  default = formattimestamp("X", "2015-10-21T00:00:00Z") # => 1445385600
}

target "default" {
  dockerfile = "Dockerfile"
  labels = {
    "org.opencontainers.image.created" = formattimestamp("YYYY-MM-DD'T'hh:mm:ssZ", SOURCE_DATE_EPOCH) # => "2015-10-21T00:00:00Z"
  }
  args = {
    build_date = formattimestamp("YYYY-MM-DD", "2025-09-16T12:00:00Z") # => "2025-09-16"
  }
}
```

## `formatlist`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    list = "${formatlist("Hi %s", ["Alice", "Bob"])}" # => ["Hi Alice","Hi Bob"]
  }
}
```

## `greaterthan`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${greaterthan(2, 5)}" # => true
  }
}
```

## `greaterthanorequalto`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${greaterthanorequalto(5, 5)}" # => true
  }
}
```

## `hasindex`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    exists = "${hasindex([10, 20, 30], 1)}"  # => true
    missing = "${hasindex([10, 20, 30], 5)}" # => false
  }
}
```

## `homedir`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    home = "${homedir()}" # => e.g., "/home/user"
  }
}
```

## `indent`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    text = "${indent(4, "Hello\nWorld")}" 
    # => "    Hello\n    World"
  }
}
```

## `index`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    val = "${index({foo = "bar", baz = "qux"}, "baz")}" # => "qux"
  }
}
```

## `indexof`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    pos = "${indexof(["a","b","c"], "b")}" # => 1
  }
}
```

## `int`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    number = "${int(3.75)}" # => 3
  }
}
```

## `join`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    csv = "${join(",", ["a","b","c"])}" # => "a,b,c"
  }
}
```

## `jsondecode`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    obj = "${jsondecode("{\"name\":\"Docker\",\"stars\":5}")}" # => {"name":"Docker","stars":5}
  }
}
```

## `jsonencode`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    str = "${jsonencode({name="Docker", stars=5})}" # => "{\"name\":\"Docker\",\"stars\":5}"
  }
}
```

## `keys`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    list = "${keys({foo = 1, bar = 2, baz = 3})}" 
    # => ["bar","baz","foo"] (sorted order)
  }
}
```

## `length`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    size = "${length([1,2,3,4])}" # => 4
  }
}
```

## `lessthan`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${lessthan(10, 3)}" # => false
  }
}
```

## `lessthanorequalto`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${lessthanorequalto(5, 7)}" # => true
  }
}
```

## `log`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    val = "${log(100, 10)}" # => 2
  }
}
```

## `lookup`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    found    = "${lookup({a="apple", b="banana"}, "a", "none")}" # => "apple"
    fallback = "${lookup({a="apple", b="banana"}, "c", "none")}" # => "none"
  }
}
```
## `lower`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    val = "${lower("HELLO")}" # => "hello"
  }
}
```

## `max`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${max(3, 9, 7)}" # => 9
  }
}
```

## `md5`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    hash = "${md5("docker")}" # => "597dd5f6a..." (hex string)
  }
}
```

## `merge`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    combined = "${merge({a=1, b=2}, {b=3, c=4})}" # => {a=1, b=3, c=4}
  }
}
```

## `min`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${min(3, 9, 7)}" # => 3
  }
}
```

## `modulo`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${modulo(10, 3)}" # => 1
  }
}
```

## `multiply`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${multiply(6, 7)}" # => 42
  }
}
```

## `negate`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${negate(7)}" # => -7
  }
}
```

## `not`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${not(true)}" # => false
  }
}
```

## `notequal`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${notequal(4, 5)}" # => true
  }
}
```

## `or`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${or(true, false)}" # => true
  }
}
```

## `parseint`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${parseint("ff", 16)}" # => 255
  }
}
```

## `pow`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${pow(3, 2)}" # => 9
  }
}
```

## `range`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${range(0, 5)}" # => [0,1,2,3,4]
  }
}
```

## `regex`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${regex("h.llo", "hello")}" # => "hello"
  }
}
```

## `regex_replace`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${regex_replace("[0-9]+", "abc123xyz", "NUM")}" # => "abcNUMxyz"
  }
}
```

## `regexall`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = matches = "${regexall("[a-z]+", "abc123xyz")}" # => ["abc","xyz"]
  }
}
```

## `replace`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${replace("banana", "na", "--")}" # => "ba-- --"
  }
}
```

## `reverse`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${reverse("stressed")}" # => "desserts"
  }
}
```

## `reverselist`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${reverselist([1,2,3])}" # => [3,2,1]
  }
}
```

## `rsadecrypt`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${rsadecrypt("eczGaDhXDbOFRZ...", "MIIEowIBAAKCAQEAgUElV5...")}"
  }
}
```

## `sanitize`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${sanitize("My App! v1.0")}" # => "My_App__v1_0"
  }
}
```

## `semvercmp`

此函数检查语义版本是否符合一组约束。
有关详细信息,请参阅[检查版本约束](https://github.com/Masterminds/semver?tab=readme-ov-file#checking-version-constraints)。

```hcl
# docker-bake.hcl
variable "ALPINE_VERSION" {
  default = "3.23"
}

target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  platforms = semvercmp(ALPINE_VERSION, ">= 3.20") ? [
    "linux/amd64",
    "linux/arm64",
    "linux/riscv64"
  ] : [
    "linux/amd64",
    "linux/arm64"
  ]
}
```

## `sethaselement`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${sethaselement([1,2,3], 2)}"  # => true
  }
}
```

## `setintersection`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${setintersection(["a","b","c"], ["b","c","d"])}" # => ["b","c"]
  }
}
```

## `setproduct`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${setproduct(["x","y"], [1,2])}" # => [["x",1],["x",2],["y",1],["y",2]]
  }
}
```

## `setsubtract`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${setsubtract([1,2,3], [2])}" # => [1,3]
  }
}
```

## `setsymmetricdifference`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${setsymmetricdifference([1,2,3], [3,4])}" # => [1,2,4]
  }
}
```

## `setunion`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${setunion(["a","b"], ["b","c"])}" # => ["a","b","c"]
  }
}
```

## `sha1`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${sha1("hello")}" # => "aaf4c61d..." (hex)
  }
}
```

## `sha256`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${sha256("hello")}" # => "2cf24dba..." (hex)
  }
}
```

## `sha512`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${sha512("hello")}" # => "9b71d224..." (hex)
  }
}
```

## `signum`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    zero = "${signum(0)}"    # => 0
    pos  = "${signum(12)}"   # => 1
    neg  = "${signum(-12)}"  # => -1
  }
}
```

## `slice`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${slice(["a","b","c","d"], 1, 3)}" # => ["b","c"]
  }
}
```

## `sort`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${sort(["b","c","a"])}" # => ["a","b","c"]
  }
}
```

## `split`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${split(",", "a,b,c")}" # => ["a","b","c"]
  }
}
```

## `strlen`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${strlen("Docker")}" # => 6
  }
}
```

## `substr`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${substr("abcdef", 2, 3)}" # => "cde"
  }
}
```

## `subtract`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${subtract(10, 3)}" # => 7
  }
}
```

## `timeadd`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${timeadd("2025-09-24T12:00:00Z", "1h30m")}" # => "2025-09-24T13:30:00Z"
  }
}
```

## `timestamp`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${timestamp()}" # => current RFC3339 time at evaluation
  }
}
```

## `title`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${title("hello world-from_docker")}" # => "Hello World-From_Docker"
  }
}
```

## `trim`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${trim("--hello--", "-")}" # => "hello"
  }
}
```

## `trimprefix`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${trimprefix("docker-build", "docker-")}" # => "build"
  }
}
```

## `trimspace`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${trimspace("   hello   ")}" # => "hello"
  }
}
```

## `trimsuffix`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${trimsuffix("filename.txt", ".txt")}" # => "filename"
  }
}
```

## `try`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    # 第一个表达式出错(无效的十六进制),第二个成功 → 返回 255
    val1 = "${try(parseint("zz", 16), parseint("ff", 16))}" # => 255

    # 第一个表达式出错(缺少键),使用回退字符串
    val2 = "${try(index({a="apple"}, "b"), "fallback")}"    # => "fallback"
  }
}
```

## `unixtimestampparse`

返回的对象具有以下属性:
* `year` (Number) unix 时间戳的年份。
* `year_day` (Number) unix 时间戳的一年中的第几天,对于非闰年范围为 1-365,闰年范围为 1-366。
* `day` (Number) unix 时间戳的一个月中的第几天。
* `month` (Number) unix 时间戳的月份。
* `month_name` (String) unix 时间戳的月份名称(例如"January")。
* `weekday` (Number) unix 时间戳的星期几。
* `weekday_name` (String) unix 时间戳的星期几名称(例如"Sunday")。
* `hour` (Number) unix 时间戳的一天中的小时,范围为 0-23。
* `minute` (Number) unix 时间戳的小时内的分钟偏移量,范围为 0-59。
* `second` (Number) unix 时间戳的分钟内的秒偏移量,范围为 0-59。
* `rfc3339` (String) RFC3339 格式字符串。
* `iso_year` (Number) ISO 8601 年份数字。
* `iso_week` (Number) ISO 8601 周数。

```hcl
# docker-bake.hcl
variable "SOURCE_DATE_EPOCH" {
  type    = number
  default = 1690328596
}

target "default" {
  args = {
    SOURCE_DATE_EPOCH = SOURCE_DATE_EPOCH
  }
  labels = {
    "org.opencontainers.image.created" = unixtimestampparse(SOURCE_DATE_EPOCH).rfc3339
  }
}
```

## `upper`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    result = "${upper("hello")}" # => "HELLO"
  }
}
```

## `urlencode`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    url = "${urlencode("a b=c&d")}" # => "a+b%3Dc%26d"
  }
}
```

## `uuidv4`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    id = "${uuidv4()}" # => random v4 UUID each evaluation
  }
}
```

## `uuidv5`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    # 根据 RFC 4122 使用 DNS 命名空间 UUID
    # "6ba7b810-9dad-11d1-80b4-00c04fd430c8"
    id = "${uuidv5("6ba7b810-9dad-11d1-80b4-00c04fd430c8", "example.com")}"
    # => 对于"example.com"始终为"9073926b-929f-31c2-abc9-fad77ae3e8eb"
  }
}
```

## `values`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    vals = "${values({a=1, c=3, b=2})}" # => [1,2,3] (按键排序: a,b,c)
  }
}
```

## `zipmap`

```hcl
# docker-bake.hcl
target "webapp-dev" {
  dockerfile = "Dockerfile.webapp"
  tags = ["docker.io/username/webapp:latest"]
  args = {
    obj = "${zipmap(["name","stars"], ["Docker", 5])}" # => {name="Docker", stars=5}
  }
}
```
