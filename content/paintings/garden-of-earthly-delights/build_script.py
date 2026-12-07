"""Kịch bản Socratic: Khu vườn lạc thú trần tục (Hieronymus Bosch).
Chạy: python content/paintings/garden-of-earthly-delights/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Garden of Earthly Delights"
P = "Museo del Prado: The Garden of Earthly Delights Triptych (P002823)"
BRIEF = {
 "title_vi": "Khu vườn lạc thú trần tục", "artist_vi": "Hieronymus Bosch", "painting_type": "figure",
 "figure_terms": "vườn Địa Đàng, khu vườn lạc thú, Người-cây và địa ngục âm nhạc",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Vườn Địa Đàng", "short": "Địa Đàng",
   "keywords": ["địa đàng", "adam", "eva", "đài phun nước", "hươu cao cổ", "tấm trái"]},
  {"id": "BRANCH_2B", "title": "Khu vườn lạc thú", "short": "Khu vườn",
   "keywords": ["khu vườn", "tấm giữa", "trái cây khổng lồ", "hồ tròn", "cưỡi ngựa", "quả dâu"]},
  {"id": "BRANCH_2C", "title": "Người-cây", "short": "Người-cây",
   "keywords": ["người-cây", "vỏ trứng", "kèn túi", "thân cây mục", "gương mặt", "quán rượu"]},
  {"id": "BRANCH_2D", "title": "Địa ngục âm nhạc", "short": "Địa ngục",
   "keywords": ["địa ngục", "đàn hạc", "đàn luýt", "nhạc cụ", "tra tấn", "tấm phải"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "từ tươi vui sang kỳ dị rồi đáng sợ"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem mở hai cánh tranh như mở một cuốn sách"},
                 "BRANCH_3C": {"title": "Niềm vui và cám dỗ", "focus": "ranh giới giữa niềm vui vô tư và cám dỗ dẫn tới hậu quả"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": P + "; " + W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "bosch", "prado", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Hieronymus Bosch vẽ bức tam liên họa trong khoảng năm 1490–1510, khi ông chừng 40 đến 60 tuổi, bằng sơn dầu trên gỗ sồi; mặt ngoài vẽ một màu xám. Tranh cao 185,8 cm; tấm giữa rộng 172,5 cm, mỗi cánh rộng 76,5 cm. Tranh ở Bảo tàng Prado, Madrid, từ năm 1939."},
  {"code": "C2", "topic": "Mặt ngoài: ngày thứ ba của Sáng Tạo", "source": W,
   "keywords": ["mặt ngoài", "gấp lại", "màu xám", "sáng tạo", "quả cầu", "ngày thứ ba"],
   "trigger_condition": "Hỏi mặt ngoài vẽ gì",
   "content": "Khi gấp hai cánh lại, mặt ngoài hiện ra một bức tranh xám xanh, không màu: trái đất trong một quả cầu trong suốt, chỉ có đá và cây cỏ, chưa có người hay vật, tức ngày thứ ba của cuộc Sáng Tạo. Chúa đội mũ miện, nhỏ xíu ở góc trên bên trái, kèm câu Thánh vịnh: 'Người phán một lời là mọi sự được dựng nên'. Mặt ngoài xám làm màu sắc bên trong càng rực rỡ khi mở ra."},
  {"code": "C3", "topic": "Tấm trái: vườn Địa Đàng", "source": W,
   "keywords": ["địa đàng", "adam", "eva", "con thỏ", "cây long huyết", "hươu cao cổ"],
   "trigger_condition": "Hỏi tấm bên trái vẽ gì",
   "content": "Tấm trái thường được hiểu là lúc Chúa trao Eva cho Adam trong vườn Địa Đàng; Adam vừa tỉnh giấc, Chúa trẻ trung, mắt xanh, tóc vàng xoăn, giơ tay ban phép lành. Sau lưng Eva, những con thỏ, biểu tượng của sự sinh sôi, đùa trên cỏ; cây long huyết bên kia có lẽ tượng trưng cho sự sống đời đời. Phía sau có hươu cao cổ, khỉ cưỡi voi, sư tử: nhiều con vật Bosch biết qua sách du ký thời ấy."},
  {"code": "C4", "topic": "Tấm giữa: khu vườn lạc thú", "source": W,
   "keywords": ["tấm giữa", "trái cây khổng lồ", "không có chúa", "tự do", "con chim khổng lồ"],
   "trigger_condition": "Hỏi tấm giữa vẽ gì, vì sao có trái cây khổng lồ",
   "content": "Tấm giữa chung đường chân trời với tấm trái. Khu vườn đầy những người khỏa thân cùng thú vật, cây cỏ, trái cây. Sinh vật kỳ ảo lẫn với con vật thật; trái cây bình thường to lên khổng lồ; chim to hơn người, cá đi trên cạn. Khác với hai tam liên họa khác của Bosch, Chúa không có mặt ở tấm giữa: con người dường như tự do làm theo ý mình, nhiều người vui đùa hồn nhiên, như hòa làm một với thiên nhiên."},
  {"code": "C5", "topic": "Cảnh báo hay thiên đường đã mất?", "source": W, "certainty": "contested",
   "keywords": ["cảnh báo", "cám dỗ", "thiên đường đã mất", "ý nghĩa", "tranh cãi"],
   "trigger_condition": "Hỏi bức tranh muốn nói gì, cảnh báo điều gì",
   "content": "Vì niềm tin tôn giáo của Bosch, người ta thường đọc bức tranh như lời cảnh báo về hiểm họa của cám dỗ. Nhưng các nhà sử học nghệ thuật thế kỷ 20 chia rẽ: tấm giữa là một lời răn đạo đức, hay một bức tranh toàn cảnh về thiên đường đã mất? Theo Hans Belting, ba tấm cho thấy ý niệm rằng trước khi sa ngã, con người hồn nhiên không có ranh giới thiện ác, không biết đến hậu quả."},
  {"code": "C6", "topic": "Tấm phải: địa ngục rất đời thường", "source": W,
   "keywords": ["địa ngục", "ban đêm", "thành phố cháy", "băng giá", "đời thường", "bảy mối tội"],
   "trigger_condition": "Hỏi tấm bên phải vẽ gì",
   "content": "Tấm phải là địa ngục, chìm trong đêm, lạnh lẽo với màu lạnh và dòng nước đóng băng; xa xa là thành phố bốc cháy. Điều mới mẻ của Bosch là địa ngục không phải nơi tưởng tượng mà là một thế giới có nhiều thứ của đời thường. Những hình phạt có thể tượng trưng cho bảy mối tội đầu, hình phạt nào hợp với tội nấy."},
  {"code": "C7", "topic": "Người-cây", "source": W, "certainty": "contested",
   "keywords": ["người-cây", "vỏ trứng vỡ", "kèn túi", "chân dung tự họa", "quán rượu"],
   "trigger_condition": "Hỏi Người-cây là ai",
   "content": "Tâm điểm tấm phải là 'Người-cây': thân là một vỏ trứng vỡ, bên trong có một quán rượu nhỏ, đứng trên những thứ như cánh tay vặn vẹo hay thân cây mục; trên đầu là chiếc đĩa có một chiếc kèn túi khổng lồ. Gương mặt ngoảnh nhìn ra ngoài, vừa bâng khuâng vừa cam chịu. Hans Belting cho rằng đó có thể là chân dung tự họa của Bosch, như một chữ ký."},
  {"code": "C8", "topic": "Địa ngục âm nhạc", "source": W,
   "keywords": ["nhạc cụ", "đàn hạc", "đàn luýt", "dàn hợp xướng", "âm nhạc của xác thịt"],
   "trigger_condition": "Hỏi vì sao có nhạc cụ ở địa ngục",
   "content": "Ở tiền cảnh tấm phải, người bị đóng đinh vào đàn hạc, đàn luýt, như một ẩn dụ về âm nhạc, làm nổi sự đối lập giữa lạc thú và hình phạt; một dàn hợp xướng hát theo bản nhạc. Nhóm này được gọi là 'Địa ngục của nhạc công'. Thời ấy, nhạc cụ thường mang hàm ý xác thịt; sách răn dạy gọi dục vọng là 'âm nhạc của xác thịt'."},
  {"code": "C9", "topic": "Niên đại và người sở hữu đầu tiên", "source": W,
   "keywords": ["niên đại", "vòng gỗ", "năm 1517", "nhà nassau", "brussels", "bức tranh cây dâu"],
   "trigger_condition": "Hỏi bức tranh vẽ cho ai, từ đâu đến",
   "content": "Niên đại bức tranh chưa chắc chắn. Phân tích vòng gỗ cho thấy gỗ sồi có từ khoảng 1460–1466. Bức tranh được ghi nhận lần đầu năm 1517, một năm sau khi Bosch mất, trong cung điện của các bá tước nhà Nassau ở Brussels, nơi nhiều nguyên thủ ghé thăm. Năm 1605 người ta gọi nó là 'bức tranh cây dâu', vì quả của cây dâu tây rừng xuất hiện nổi bật ở tấm giữa."},
  {"code": "C10", "topic": "Ba tấm đọc từ trái sang phải", "source": W,
   "keywords": ["tam liên họa", "trái sang phải", "thứ tự", "haywain", "phán xét cuối cùng"],
   "trigger_condition": "Hỏi ba tấm tranh kể chuyện gì, đọc thế nào",
   "content": "Bosch vẽ ba tam liên họa lớn: 'Phán xét cuối cùng', 'Xe cỏ khô' và bức này, đều đọc từ trái sang phải, mỗi tấm cần cho ý nghĩa cả bức. Tranh thời ấy thường đặt vườn Địa Đàng ở cánh trái, Phán xét hay địa ngục ở cánh phải, chủ đề chính ở giữa. Vì nội dung quá táo bạo của tấm giữa và tấm phải, người ta cho rằng tranh khó được làm cho nhà thờ hay tu viện."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Ba tấm tranh kể chuyện gì?",
                     "Người-cây là ai?", "Vì sao có trái cây khổng lồ?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh ba tấm một lượt: vườn Địa Đàng xanh tươi bên trái, khu vườn đông đúc kỳ lạ ở giữa, địa ngục tối đen bên phải. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Kỳ ảo", "Bạn thấy một thế giới kỳ ảo.", q("Q1.1_A")),
   ("Rối mắt", "Bạn thấy quá nhiều thứ, rối mắt.", q("Q1.1_B")),
   ("Tươi vui", "Bạn thấy sự tươi vui, nhiều màu sắc.", q("Q1.1_C")),
   ("Đáng sợ", "Bạn thấy có phần đáng sợ.", q("Q1.1_D")),
   ("Tò mò", "Bạn tò mò muốn nhìn từng chi tiết.", q("Q1.1_E")),
   ("Như một giấc mơ", "Bạn thấy như một giấc mơ lạ.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác kỳ ảo ấy đến từ đâu, theo bạn?", [
   ("Đài phun nước hồng", "Bạn thấy nó ở đài phun nước hồng như san hô.", b("BRANCH_2A")),
   ("Tháp đá phía xa", "Bạn thấy nó ở những tháp đá hồng, cầu xanh phía xa.", b("BRANCH_2B")),
   ("Người-cây", "Bạn thấy nó ở sinh vật thân vỏ trứng bên phải.", b("BRANCH_2C")),
   ("Cả ba tấm", "Bạn thấy nó trải khắp cả ba tấm.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi vào thế giới kỳ ảo ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự rối mắt ấy rõ nhất ở đâu, theo bạn?", [
   ("Đám đông tấm giữa", "Bạn thấy nó ở đám đông tấm giữa.", b("BRANCH_2B")),
   ("Đêm tối tấm phải", "Bạn thấy nó ở những thứ chen chúc trong đêm tấm phải.", b("BRANCH_2D")),
   ("Con vật khắp nơi", "Bạn thấy nó ở những con vật khắp nơi.", b("BRANCH_2A")),
   ("Kín cả ba tấm", "Bạn thấy cả ba tấm đều kín đặc.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng gỡ từng phần cho đỡ rối nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự tươi vui ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Trái cây to", "Bạn thấy nó ở những trái cây to khổng lồ.", b("BRANCH_2B")),
   ("Cỏ xanh tấm trái", "Bạn thấy nó ở đồng cỏ xanh tấm trái.", b("BRANCH_2A")),
   ("Màu hồng, xanh, vàng", "Bạn thấy nó ở những màu hồng, xanh, vàng.", b("BRANCH_2E"), CL),
   ("Đoàn người quanh hồ", "Bạn thấy nó ở đoàn người cưỡi thú quanh hồ.", b("BRANCH_2B")),
 ], fb="Mình cùng xem niềm vui ấy có thật trọn vẹn không nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Nỗi sợ ấy đến từ đâu, theo bạn?", [
   ("Thành phố cháy", "Bạn thấy nó từ thành phố bốc cháy.", b("BRANCH_2E"), CL),
   ("Đàn hạc khổng lồ", "Bạn thấy nó từ đàn hạc, đàn luýt khổng lồ.", b("BRANCH_2D")),
   ("Gương mặt kỳ dị", "Bạn thấy nó từ gương mặt kỳ dị của Người-cây.", b("BRANCH_2C")),
   ("Bóng tối", "Bạn thấy nó từ bóng tối phủ tấm phải.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần nỗi sợ ấy, chậm thôi nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Bạn muốn nhìn chi tiết nào trước?", [
   ("Con hươu cao cổ", "Bạn muốn nhìn con hươu cao cổ ở tấm trái.", b("BRANCH_2A")),
   ("Những con chim to", "Bạn muốn nhìn những con chim to hơn người.", b("BRANCH_2B")),
   ("Chiếc kèn túi", "Bạn muốn nhìn chiếc kèn túi trên đầu Người-cây.", b("BRANCH_2C")),
   ("Cuốn sách nhạc", "Bạn muốn nhìn cuốn sách nhạc ở tấm phải.", b("BRANCH_2D")),
 ], fb="Bức tranh này có hàng trăm chi tiết, mình cùng bắt đầu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác như mơ ấy đến từ đâu, theo bạn?", [
   ("Mọi thứ sai tỉ lệ", "Bạn thấy nó từ mọi thứ sai tỉ lệ.", b("BRANCH_2B")),
   ("Phong cảnh xanh xa", "Bạn thấy nó từ phong cảnh xanh mờ phía xa.", b("BRANCH_2A")),
   ("Sinh vật lai", "Bạn thấy nó từ những sinh vật nửa người nửa vật.", b("BRANCH_2C")),
   ("Từ ngày sang đêm", "Bạn thấy nó từ ánh sáng đổi từ ngày sang đêm.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo giấc mơ ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Địa Đàng", "Bạn chọn tấm trái, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Khu vườn", "Bạn chọn tấm giữa, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Người-cây", "Bạn chọn Người-cây ở tấm phải, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Địa ngục", "Bạn chọn những nhạc cụ ở tấm phải, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cả ba tấm và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn tấm bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đài phun nước hồng", "Bạn để ý đài phun nước hồng giữa hồ.", q("Q2A.2_A")),
   ("Hươu cao cổ", "Bạn để ý con hươu cao cổ trắng.", q("Q2A.2_A")),
   ("Ba nhân vật", "Bạn để ý ba nhân vật trên đồng cỏ.", q("Q2A.2_B")),
   ("Sinh vật dưới hồ", "Bạn để ý những sinh vật lạ ở hồ phía dưới.", q("Q2A.2_C")),
 ], fb="Tấm trái là vườn Địa Đàng, nơi mọi chuyện bắt đầu."),
 "Q2A.2_A": Q("Mình đã phóng to vườn Địa Đàng rồi đó: một đài phun nước hồng mảnh, nhọn như san hô đứng giữa hồ xanh; bên cạnh là hươu cao cổ trắng, voi và những con vật nhỏ trên đồng cỏ. Bạn thấy khu vườn ấy thế nào?", [
   ("Thanh bình", "Bạn thấy thanh bình.", None),
   ("Lạ lùng", "Bạn thấy lạ lùng.", None),
   ("Như truyện cổ tích", "Bạn thấy như truyện cổ tích.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đếm những con vật bạn nhận ra nhé.", None),
 ], fb="Nhiều con vật Bosch biết qua sách du ký của thời ấy.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi tấm bên trái vẽ gì", "C3")),
 "Q2A.3_A": Q("Hươu cao cổ, voi, sư tử là những con vật rất lạ với người châu Âu thời ấy. Bạn nghĩ vì sao Bosch đưa chúng vào vườn Địa Đàng?", [
   ("Để vườn thêm kỳ diệu", "Bạn nghĩ để vườn thêm kỳ diệu.", None),
   ("Để khoe hiểu biết", "Bạn nghĩ để khoe hiểu biết với người xem.", None),
   ("Để có đủ mọi loài", "Bạn nghĩ để có đủ mọi loài vật.", None),
 ], fb="Bosch hướng tới những người xem quý tộc, có học, biết sách du ký.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu bạn được đi dạo trong vườn Địa Đàng ấy, bạn muốn đến gần con vật nào nhất?", [
   ("Hươu cao cổ", "Bạn muốn đến gần hươu cao cổ.", None),
   ("Con voi", "Bạn muốn đến gần con voi.", None),
   ("Những con thỏ", "Bạn muốn đến gần những con thỏ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào khu vườn là cách bước vào thế giới của bức tranh.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Trên đồng cỏ, một người mặc áo hồng nắm tay một người phụ nữ, trao cho một người đàn ông vừa tỉnh dậy. Bạn đoán đó là cảnh gì?", [
   ("Một đám cưới", "Bạn đoán đó là một đám cưới.", None),
   ("Chúa trao Eva cho Adam", "Bạn đoán đó là Chúa trao Eva cho Adam.", None),
   ("Mình không chắc", "Không chắc cũng không sao, mình kể thêm nhé.", None),
 ], fb="Cảnh này thường được hiểu là Chúa trao Eva cho Adam.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi tấm bên trái vẽ gì", "C3")),
 "Q2A.3_B": Q("Chúa ở đây trẻ trung, tóc vàng xoăn, khác với hình ông già râu bạc thường thấy. Bạn thấy điều đó thế nào?", [
   ("Mới lạ", "Bạn thấy mới lạ.", None),
   ("Gần gũi hơn", "Bạn thấy gần gũi hơn.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn gương mặt người áo hồng nhé.", None),
 ], fb="Gương mặt trẻ có thể gợi tới hình ảnh Chúa Kitô.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Ở hồ phía dưới, những sinh vật kỳ lạ bò lên từ một cái hố, có con thật, có con tưởng tượng. Bạn thấy chúng thế nào?", [
   ("Vui mắt", "Bạn thấy vui mắt.", None),
   ("Hơi đáng ngại", "Bạn thấy hơi đáng ngại.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía dưới cùng của tấm trái nhé.", None),
 ], fb="Ngay trong vườn Địa Đàng đã có những điều không hoàn toàn yên lành.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Có người thấy ngay ở tấm trái đã có dấu hiệu của rắc rối: một con mèo ngậm con thằn lằn, một con sư tử vồ mồi. Bạn thấy vườn Địa Đàng có thật hoàn hảo không?", [
   ("Có", "Bạn thấy vẫn hoàn hảo.", None),
   ("Không hẳn", "Bạn thấy không hoàn toàn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử tìm con sư tử ở phía xa nhé.", None),
 ], fb="Một số nhà nghiên cứu thấy tấm trái đã báo trước những gì sẽ đến.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn tấm giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đoàn người quanh hồ", "Bạn để ý đoàn người cưỡi thú quanh cái hồ tròn.", q("Q2B.2_A")),
   ("Hồ tròn", "Bạn để ý cái hồ tròn ở giữa.", q("Q2B.2_A")),
   ("Trái cây khổng lồ", "Bạn để ý những trái cây to khổng lồ.", q("Q2B.2_B")),
   ("Tháp đá phía xa", "Bạn để ý những tháp đá hồng, cầu xanh phía xa.", q("Q2B.2_C")),
 ], fb="Tấm giữa là 'khu vườn' cho bức tranh cái tên."),
 "Q2B.2_A": Q("Mình đã phóng to tấm giữa rồi đó: một đoàn người nhỏ xíu cưỡi ngựa và đủ loại thú đi vòng quanh cái hồ tròn, nơi những người khác đang tắm. Bạn thấy cảnh ấy thế nào?", [
   ("Như lễ hội", "Bạn thấy như một lễ hội.", None),
   ("Như vòng quay", "Bạn thấy như một vòng quay không dứt.", None),
   ("Hồn nhiên", "Bạn thấy hồn nhiên.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đi theo vòng người một lượt nhé.", None),
 ], fb="Nhiều người trong khu vườn vui đùa hồn nhiên, như hòa với thiên nhiên.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi tấm giữa vẽ gì", "C4")),
 "Q2B.3_A": Q("Ở tấm giữa, không thấy Chúa đâu cả. Bạn thấy điều đó làm khu vườn khác vườn Địa Đàng thế nào?", [
   ("Tự do hơn", "Bạn thấy tự do hơn.", None),
   ("Thiếu thứ gì đó", "Bạn thấy thiếu thứ gì đó.", None),
   ("Không khác lắm", "Bạn thấy không khác lắm.", None),
 ], fb="Không có Chúa, con người dường như làm theo ý mình.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn được nhập vào đoàn người cưỡi thú, bạn muốn cưỡi con gì?", [
   ("Ngựa trắng", "Bạn muốn cưỡi ngựa trắng.", None),
   ("Một con thú lạ", "Bạn muốn cưỡi một con thú lạ.", None),
   ("Không muốn cưỡi", "Bạn chỉ muốn đứng xem.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào khu vườn là cách cảm được niềm vui ấy.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Những quả dâu, quả anh đào to hơn cả người, người chui vào trong trái cây. Bạn thấy trái cây khổng lồ ấy gợi gì?", [
   ("Sự sung túc", "Bạn thấy sự sung túc.", None),
   ("Niềm vui ngắn ngủi", "Bạn thấy niềm vui ngắn ngủi như trái cây chín.", None),
   ("Một giấc mơ", "Bạn thấy như một giấc mơ.", None),
 ], fb="Năm 1605, bức tranh được gọi là 'bức tranh cây dâu'.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi vì sao có trái cây khổng lồ", "C9")),
 "Q2B.3_B": Q("Trái cây chín ngọt nhưng mau hỏng. Bạn nghĩ Bosch dùng trái cây để nói gì về những niềm vui trong vườn?", [
   ("Đẹp mà mau tàn", "Bạn nghĩ để nói niềm vui đẹp mà mau tàn.", None),
   ("Ngọt ngào", "Bạn nghĩ để nói niềm vui ngọt ngào.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, ý nghĩa tấm giữa vẫn còn tranh cãi.", None),
 ], fb="Người ta vẫn tranh cãi tấm giữa là lời răn hay là thiên đường đã mất.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C5")),
 "Q2B.2_C": Q("Phía xa là những tháp đá hồng, cầu xanh kỳ dị như mọc lên từ nước. Bạn thấy chúng giống gì?", [
   ("Lâu đài cổ tích", "Bạn thấy như lâu đài cổ tích.", None),
   ("San hô", "Bạn thấy như san hô.", None),
   ("Không giống gì", "Bạn thấy chúng không giống thứ gì có thật.", None),
 ], fb="Đường chân trời tấm giữa khớp đúng với tấm trái.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Đường chân trời ở tấm giữa nối liền với tấm trái. Bạn nghĩ vì sao họa sĩ nối hai tấm như vậy?", [
   ("Cùng một thế giới", "Bạn nghĩ để cho thấy cùng một thế giới.", None),
   ("Một câu chuyện tiếp nối", "Bạn nghĩ để kể một câu chuyện tiếp nối.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn đường chân trời hai tấm nhé.", None),
 ], fb="Ba tấm được đọc từ trái sang phải như một câu chuyện.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi ba tấm kể chuyện gì", "C10")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sinh vật lạ ở giữa tấm phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Thân vỏ trứng", "Bạn để ý thân như một vỏ trứng vỡ.", q("Q2C.2_A")),
   ("Kèn túi trên đầu", "Bạn để ý chiếc kèn túi hồng trên đầu.", q("Q2C.2_A")),
   ("Gương mặt ngoảnh ra", "Bạn để ý gương mặt ngoảnh nhìn ra.", q("Q2C.2_B")),
   ("Hai thân cây mục", "Bạn để ý hai thân cây mục làm chân.", q("Q2C.2_C")),
 ], fb="Sinh vật này được gọi là 'Người-cây'."),
 "Q2C.2_A": Q("Mình đã phóng to Người-cây rồi đó: một sinh vật kỳ dị: thân là vỏ trứng vỡ có quán rượu nhỏ bên trong, đứng trên hai thân cây mục, đầu đội một chiếc đĩa có kèn túi hồng; gương mặt người ngoảnh nhìn ra. Bạn thấy sinh vật ấy thế nào?", [
   ("Kỳ quái", "Bạn thấy kỳ quái.", None),
   ("Buồn", "Bạn thấy buồn.", None),
   ("Buồn cười", "Bạn thấy hơi buồn cười.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn kỹ gương mặt nhé.", None),
 ], fb="Người-cây là tâm điểm của tấm địa ngục.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi Người-cây là ai", "C7")),
 "Q2C.3_A": Q("Bên trong vỏ trứng vỡ là một quán rượu nhỏ có người ngồi. Bạn thấy chi tiết ấy nói gì?", [
   ("Địa ngục như đời thường", "Bạn thấy địa ngục giống đời thường.", None),
   ("Cuộc vui không dứt", "Bạn thấy cuộc vui vẫn không dứt dù ở địa ngục.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn vào chỗ vỏ trứng vỡ nhé.", None),
 ], fb="Bosch vẽ địa ngục như một thế giới có nhiều thứ của đời thường.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi tấm bên phải vẽ gì", "C6")),
 "Q2C.4_A": Q("Nếu Người-cây có thể nói một câu với người xem, bạn nghĩ đó sẽ là câu gì?", [
   ("Ta đã thấy hết", "Bạn nghe nó nói nó đã thấy hết.", None),
   ("Đừng như ta", "Bạn nghe nó khuyên đừng như nó.", None),
   ("Chào mừng", "Bạn nghe nó chào mừng một cách mỉa mai.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, gương mặt nó có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Gương mặt Người-cây ngoảnh nhìn ra ngoài, vừa bâng khuâng vừa cam chịu. Bạn thấy nó đang nhìn ai?", [
   ("Nhìn người xem", "Bạn thấy nó đang nhìn mình.", None),
   ("Nhìn xa xăm", "Bạn thấy nó nhìn xa xăm.", None),
   ("Nhìn lại khu vườn", "Bạn thấy nó nhìn lại khu vườn đã qua.", None),
 ], fb="Có nhà nghiên cứu cho rằng đó là chân dung tự họa của Bosch.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nếu đó là chân dung của chính Bosch, như một chữ ký, bạn thấy ông tự đặt mình vào địa ngục có ý gì?", [
   ("Tự giễu", "Bạn thấy ông tự giễu mình.", None),
   ("Nhận mình cũng có lỗi", "Bạn thấy ông nhận mình cũng như mọi người.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây chỉ là một giả thuyết.", None),
 ], fb="Belting thấy ở gương mặt một nét mỉa mai và ánh nhìn nghiêng như chữ ký của nghệ sĩ.", d=b("BRANCH_3B")),
 "Q2C.2_C": Q("Người-cây đứng trên hai thân cây mục có gai đâm vào thân vỏ trứng mỏng manh. Bạn thấy nó vững hay chênh vênh?", [
   ("Chênh vênh", "Bạn thấy chênh vênh.", None),
   ("Đứng được là lạ", "Bạn thấy nó đứng được là lạ.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía dưới thân vỏ trứng nhé.", None),
 ], fb="Vỏ trứng mỏng, gai nhọn: một thân thể dễ vỡ.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Vỏ trứng thường gắn với sự khởi đầu, ở đây lại vỡ trong địa ngục. Bạn thấy hình ảnh ấy gợi gì?", [
   ("Sự sống bị phá", "Bạn thấy sự sống bị phá.", None),
   ("Sự trống rỗng", "Bạn thấy sự trống rỗng.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, cứ để hình ảnh ấy lại đó.", None),
 ], fb="Bosch để người xem tự đọc những hình ảnh của mình.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn phía dưới tấm phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đàn hạc vàng", "Bạn để ý cây đàn hạc vàng khổng lồ.", q("Q2D.2_A")),
   ("Đàn quay", "Bạn để ý cây đàn quay to như cánh cửa.", q("Q2D.2_A")),
   ("Sách nhạc", "Bạn để ý cuốn sách nhạc mở.", q("Q2D.2_B")),
   ("Thành phố cháy", "Bạn để ý thành phố bốc cháy phía trên.", q("Q2D.2_C")),
 ], fb="Nhạc cụ ở đây không còn để vui."),
 "Q2D.2_A": Q("Mình đã phóng to góc ấy rồi đó: một cây đàn hạc vàng và một cây đàn quay khổng lồ đứng giữa bóng tối, người nhỏ xíu bị mắc vào dây đàn; bên dưới là một cuốn sách nhạc mở. Bạn thấy cảnh ấy thế nào?", [
   ("Rùng rợn", "Bạn thấy rùng rợn.", None),
   ("Mỉa mai", "Bạn thấy mỉa mai.", None),
   ("Kỳ quặc", "Bạn thấy kỳ quặc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so nhạc cụ với người nhỏ xíu nhé.", None),
 ], fb="Nhóm này được gọi là 'Địa ngục của nhạc công'.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi vì sao có nhạc cụ ở địa ngục", "C8")),
 "Q2D.3_A": Q("Thời ấy, nhạc cụ thường gắn với những thú vui xác thịt. Bạn thấy Bosch đổi niềm vui âm nhạc thành hình phạt để nói gì?", [
   ("Vui quá thành tội", "Bạn thấy ông nói vui quá sẽ thành tội.", None),
   ("Phạt đúng tội", "Bạn thấy ông cho hình phạt hợp với tội.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là một cách đọc của thời ấy.", None),
 ], fb="Sách răn dạy thời ấy gọi dục vọng là 'âm nhạc của xác thịt'.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu bạn nghe được tiếng của 'dàn nhạc' địa ngục ấy, bạn nghĩ nó vang lên thế nào?", [
   ("Chói tai", "Bạn nghe chói tai.", None),
   ("Lạc điệu", "Bạn nghe lạc điệu.", None),
   ("Im lặng đáng sợ", "Bạn nghe như một sự im lặng đáng sợ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Một cuốn sách nhạc mở ở dưới đất, có người hát theo. Bạn thấy chi tiết ấy thế nào?", [
   ("Như hát lễ", "Bạn thấy như hát trong lễ.", None),
   ("Mỉa mai", "Bạn thấy mỉa mai.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn dưới chân cây đàn hạc nhé.", None),
 ], fb="Một dàn hợp xướng hát theo bản nhạc giữa địa ngục.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Âm nhạc ở tấm giữa có lẽ vui tươi, ở tấm phải thì thành hình phạt. Bạn thấy sự đối lập ấy làm gì cho bức tranh?", [
   ("Làm rõ bài học", "Bạn thấy nó làm rõ bài học.", None),
   ("Làm người xem giật mình", "Bạn thấy nó làm người xem giật mình.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn lại tấm giữa rồi tấm phải nhé.", None),
 ], fb="Đối lập giữa lạc thú và hình phạt là chìa khóa của tấm phải.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Phía trên tấm phải, thành phố bốc cháy, ánh lửa đỏ hắt xuống mặt nước. Bạn thấy ánh lửa ấy thế nào?", [
   ("Đáng sợ", "Bạn thấy đáng sợ.", None),
   ("Đẹp lạ", "Bạn thấy đẹp một cách lạ.", None),
   ("Như chiến tranh", "Bạn thấy như chiến tranh.", None),
 ], fb="Địa ngục chìm trong đêm, chỉ sáng nhờ lửa.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Tấm phải lạnh lẽo, có dòng nước đóng băng, dù có lửa. Bạn thấy lửa và băng cùng một chỗ gợi gì?", [
   ("Không có chỗ dễ chịu", "Bạn thấy không có chỗ nào dễ chịu.", None),
   ("Mâu thuẫn", "Bạn thấy mâu thuẫn.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử tìm mặt băng ở giữa tấm phải nhé.", None),
 ], fb="Màu lạnh và nước đóng băng làm tấm phải trái hẳn hơi ấm của tấm giữa.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi tấm bên phải vẽ gì", "C6")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả ba tấm nhé. Bạn nghĩ nên đọc chúng theo thứ tự nào?", [
   ("Từ trái sang phải", "Bạn đọc từ trái sang phải.", None),
   ("Từ giữa ra hai bên", "Bạn đọc từ giữa ra hai bên.", None),
   ("Không theo thứ tự", "Bạn thấy không cần thứ tự.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn ánh sáng từ trái sang phải nhé.", None),
 ], fb="Ba tấm thường được đọc từ trái sang phải: Địa Đàng, khu vườn, địa ngục.", d=q("Q2E.2"),
    **trig("Người dùng hỏi ba tấm kể chuyện gì", "C10")),
 "Q2E.2": Q("Khi gấp hai cánh lại, mặt ngoài chỉ có một màu xám xanh: trái đất trong buổi đầu tạo dựng. Bạn thấy mở tranh ra từ xám sang màu rực rỡ sẽ tạo cảm giác gì?", [
   ("Bất ngờ", "Bạn thấy bất ngờ.", None),
   ("Như mở cửa", "Bạn thấy như mở một cánh cửa.", None),
   ("Như mở sách", "Bạn thấy như mở một cuốn sách.", None),
 ], fb="Mặt ngoài xám làm màu sắc bên trong càng rực rỡ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi mặt ngoài vẽ gì", "C2")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng chỉ có tấm giữa, không có hai cánh. Bạn thấy tấm giữa sẽ được hiểu thế nào?", [
   ("Như một thiên đường", "Bạn thấy nó như một thiên đường.", None),
   ("Như một bữa tiệc", "Bạn thấy nó như một bữa tiệc vui.", None),
   ("Khó hiểu hơn", "Bạn thấy khó hiểu hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả ba tấm nhé.", None),
 ], fb="Hai cánh cho tấm giữa một điểm bắt đầu và một hậu quả.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Tấm trái", "Bạn thấy tấm trái sáng nhất.", q("Q2E.3_A")),
   ("Tấm giữa", "Bạn thấy tấm giữa sáng nhất.", q("Q2E.3_B")),
   ("Lửa tấm phải", "Bạn thấy ánh lửa tấm phải nổi nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng đi từ ngày sang đêm, từ trái sang phải.", _light_entry=True),
 "Q2E.3_A": Q("Tấm trái sáng trong, xanh mát. Bạn thấy ánh sáng ấy hợp với vườn Địa Đàng thế nào?", [
   ("Rất hợp", "Bạn thấy rất hợp.", None),
   ("Như buổi sáng", "Bạn thấy như buổi sáng đầu tiên.", None),
   ("Hơi lạnh", "Bạn thấy hơi lạnh.", None),
 ], fb="Tấm trái là buổi đầu của mọi chuyện.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Tấm giữa đầy màu hồng, xanh, đỏ của trái cây và người. Bạn thấy màu sắc ấy tạo cảm giác gì?", [
   ("Vui tươi", "Bạn thấy vui tươi.", None),
   ("Ngọt ngào", "Bạn thấy ngọt ngào.", None),
   ("Quá nhiều", "Bạn thấy quá nhiều.", None),
 ], fb="Tấm giữa ấm áp, trái hẳn cái lạnh của tấm phải.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Tấm phải tối đen, chỉ có lửa và vài đốm sáng. Bạn thấy bóng tối ấy làm gì cho cả bức tranh?", [
   ("Như hồi kết", "Bạn thấy như hồi kết của câu chuyện.", None),
   ("Làm hai tấm kia sáng hơn", "Bạn thấy nó làm hai tấm kia sáng hơn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so độ sáng ba tấm nhé.", None),
 ], fb="Câu chuyện đi từ ánh sáng vào bóng tối.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to một góc tấm giữa rồi đó: những con chim to hơn người: chim bói cá xanh, chim sẻ cánh vàng, vịt trời đầu xanh, một con cú nâu, đứng lẫn giữa những người nhỏ xíu. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Thế giới đảo lộn", "Bạn thấy một thế giới đảo lộn tỉ lệ.", None),
   ("Thiên nhiên lấn át", "Bạn thấy thiên nhiên lấn át con người.", None),
   ("Sự tỉ mỉ", "Bạn thấy sự tỉ mỉ của họa sĩ.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn phía trái tấm giữa, ngang lưng tranh nhé.", None),
 ], fb="Ở tiền cảnh tấm giữa, tỉ lệ và lẽ thường bị bỏ đi.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi tấm giữa vẽ gì", "C4")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đường chân trời tấm trái nối liền tấm giữa. Bạn thấy khu vườn lạc thú là tiếp nối hay phản bội vườn Địa Đàng?",
   "Nếu Chúa cũng có mặt ở tấm giữa như ở tấm trái, bạn nghĩ khu vườn sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Niềm vui ở tấm giữa, nhạc cụ thành hình phạt ở tấm phải. Bạn thấy hai tấm đặt cạnh nhau nói gì?",
   "Nếu bỏ tấm phải đi, bạn có còn thấy tấm giữa là lời cảnh báo không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Người-cây ngoảnh nhìn ra, trong khi dưới chân là địa ngục âm nhạc. Bạn thấy nó là người chứng kiến hay người chịu phạt?",
   "Nếu Người-cây nhắm mắt lại, bạn nghĩ tấm phải có bớt day dứt không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Đài phun nước hồng ở vườn Địa Đàng và Người-cây vỏ trứng vỡ ở địa ngục đều là những hình kỳ dị. Bạn thấy chúng khác nhau thế nào?",
   "Nếu đổi chỗ hai hình ấy cho nhau, bạn nghĩ bức tranh có còn đọc được không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Mặt ngoài là trái đất chưa có người, tấm trái là lúc con người xuất hiện. Bạn thấy bức tranh bắt đầu câu chuyện thế nào?",
   "Nếu không có mặt ngoài màu xám, bạn nghĩ người xem có mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Chim to hơn người, trái cây to hơn nhà. Bạn thấy việc phá tỉ lệ làm tấm giữa thành nơi nào?",
   "Nếu mọi thứ đúng tỉ lệ, bạn có còn thấy tấm giữa như một giấc mơ không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Kỳ ảo", "Bạn thấy sự kỳ ảo.", q("Q3A.2_A")),
   ("Bất an", "Bạn thấy sự bất an.", q("Q3A.2_B")),
   ("Vui rồi sợ", "Bạn thấy vui ở giữa rồi sợ ở cuối.", q("Q3A.2_C")),
   ("Châm biếm", "Bạn thấy sự châm biếm.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy kỳ ảo, vui, sợ cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự kỳ ảo hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở sinh vật lai", "Bạn thấy nó ở những sinh vật lai.", None),
   ("Ở trái cây khổng lồ", "Bạn thấy nó ở trái cây khổng lồ.", None),
   ("Ở tháp đá kỳ dị", "Bạn thấy nó ở những tháp đá kỳ dị.", None),
 ], fb="Bosch tạo ra cả một thế giới riêng trong tưởng tượng.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Cảm giác bất an ấy làm bạn thấy thế nào?", [
   ("Muốn hiểu", "Bạn muốn hiểu bức tranh hơn.", None),
   ("Không yên", "Bạn thấy không yên.", None),
   ("Hơi lạnh người", "Bạn thấy hơi lạnh người.", None),
 ], fb="Bất an đến từ việc mọi thứ không như mình quen.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bất an rõ hơn. Đó là chi tiết nào?", [
   ("Gương mặt Người-cây", "Bạn chọn gương mặt Người-cây.", q("Q3A.4")),
   ("Nhạc cụ khổng lồ", "Bạn chọn những nhạc cụ khổng lồ.", q("Q3A.4")),
   ("Niềm vui dẫn tới đâu", "Bạn chọn ý nghĩ niềm vui sẽ dẫn tới đâu; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự chuyển từ vui sang sợ rõ nhất ở đâu, theo bạn?", [
   ("Ở ánh sáng", "Bạn thấy nó ở ánh sáng từ ngày sang đêm.", None),
   ("Ở âm nhạc", "Bạn thấy nó ở âm nhạc từ vui thành phạt.", None),
   ("Ở màu sắc", "Bạn thấy nó ở màu từ ấm sang lạnh.", None),
 ], fb="Ba tấm như ba hồi của một vở kịch.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự châm biếm hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở quán rượu trong vỏ trứng", "Bạn thấy nó ở quán rượu trong vỏ trứng.", None),
   ("Ở dàn hợp xướng", "Bạn thấy nó ở dàn hợp xướng địa ngục.", None),
   ("Ở chim to hơn người", "Bạn thấy nó ở chim to hơn người.", None),
 ], fb="Bosch có giọng châm biếm sắc sảo.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ trong trẻo đến u tối", "Bạn thấy từ trong trẻo đến u tối.", None),
   ("Từ bình yên đến hỗn loạn", "Bạn thấy từ bình yên đến hỗn loạn.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ tấm trái sang tấm phải nhé.", None),
 ], fb="Đi từ trái sang phải là đi theo câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại tấm giữa", "Bạn muốn nhìn lại tấm giữa, mình cùng quay về khu vườn nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Ranh giới của lạc thú", "Bạn chọn nghĩ về niềm vui và hậu quả.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Người ta vẫn tranh cãi: tấm giữa là lời cảnh báo hay một thiên đường đã mất. Bạn nghiêng về cách đọc nào?", [
   ("Lời cảnh báo", "Bạn thấy đó là lời cảnh báo.", None),
   ("Thiên đường đã mất", "Bạn thấy đó là thiên đường đã mất.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này đã mở suốt năm trăm năm.", None),
 ], fb="Các nhà sử học nghệ thuật vẫn chia rẽ về điều này.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C5")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy kỳ ảo.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ đọc khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý hươu cao cổ, người để ý trái dâu, người để ý Người-cây.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trước bức tranh như người vừa mở hai cánh của nó ra. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người mở sách", "Bạn thấy mình như người mở một cuốn sách.", q("Q3B.2_A")),
   ("Như người lạc vào vườn", "Bạn thấy mình như người lạc vào khu vườn.", q("Q3B.2_B")),
   ("Như người được cảnh báo", "Bạn thấy mình như người đang được cảnh báo.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bức tranh là một cuốn sách, bạn đang ở trang nào?", [
   ("Trang đầu", "Bạn thấy mình ở trang đầu, vườn Địa Đàng.", None),
   ("Trang giữa", "Bạn thấy mình ở trang giữa, khu vườn.", None),
   ("Trang cuối", "Bạn thấy mình đã đọc tới trang cuối.", None),
 ], fb="Người xem quyết định mình đứng ở đâu trong câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn lạc vào khu vườn giữa, bạn sẽ làm gì?", [
   ("Vui chơi", "Bạn sẽ vui chơi.", None),
   ("Tìm đường ra", "Bạn sẽ tìm đường ra.", None),
   ("Đứng quan sát", "Bạn sẽ đứng quan sát.", None),
 ], fb="Khu vườn vừa mời gọi vừa khiến người ta dè chừng.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bức tranh là một lời cảnh báo, bạn nghĩ nó cảnh báo bạn về điều gì?", [
   ("Ham vui quá mức", "Bạn nghĩ nó cảnh báo việc ham vui quá mức.", None),
   ("Quên hậu quả", "Bạn nghĩ nó cảnh báo việc quên hậu quả.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, lời cảnh báo ấy mỗi người nghe một kiểu.", None),
 ], fb="Nhiều người đọc bức tranh như lời cảnh báo về cám dỗ.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng con cú nâu ở tấm giữa quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Ta thấy cả rồi", "Bạn nghe nó nói nó đã thấy cả.", None),
   ("Vui thôi đừng vui quá", "Bạn nghe nó khuyên vui vừa phải.", None),
   ("Mình không đoán được", "Một con cú thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một con vật cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Bức tranh từng treo trong cung điện nhà Nassau ở Brussels, nơi nhiều nguyên thủ ghé thăm. Bạn nghĩ khách quý thời ấy đứng trước nó sẽ làm gì?", [
   ("Bàn tán", "Bạn nghĩ họ sẽ bàn tán sôi nổi.", None),
   ("Tìm chi tiết", "Bạn nghĩ họ sẽ đi tìm từng chi tiết.", None),
   ("Ngượng", "Bạn nghĩ họ sẽ hơi ngượng.", None),
 ], fb="Bức tranh được ghi nhận lần đầu năm 1517 trong cung điện ấy.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bức tranh vẽ cho ai, từ đâu đến", "C9")),
}

B3C = {
 "Q3C.1": Q("Khu vườn đầy niềm vui hồn nhiên, nhưng ngay bên cạnh là địa ngục. Bạn thấy ranh giới giữa niềm vui và cám dỗ nằm ở đâu?", [
   ("Ở mức độ", "Bạn thấy nó ở mức độ: vui vừa phải là ổn.", q("Q3C.2_A")),
   ("Ở hậu quả", "Bạn thấy nó ở việc có nghĩ tới hậu quả không.", q("Q3C.2_B")),
   ("Không có ranh giới rõ", "Bạn thấy không có ranh giới rõ.", q("Q3C.2_C")),
 ], fb="Theo một cách đọc, trước khi sa ngã con người không biết đến ranh giới thiện ác.",
    **trig("Người dùng hỏi bức tranh muốn nói gì", "C5")),
 "Q3C.2_A": Q("Nhớ lại một niềm vui mà bạn thấy cần giữ chừng mực. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra niềm vui nào cũng cần chừng mực.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, mình cũng có nhiều 'khu vườn' vui thú: trò chơi, mạng xã hội, ăn uống. Bạn thấy bức tranh có còn nói được với thời nay không?", [
   ("Có, rất hợp", "Bạn thấy rất hợp với thời nay.", None),
   ("Một phần", "Bạn thấy hợp một phần.", None),
   ("Không", "Bạn thấy không còn hợp.", None),
 ], fb="Câu hỏi về lạc thú và chừng mực vẫn còn nguyên.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có người đọc tấm giữa như thiên đường hồn nhiên, có người đọc như sân chơi của tội lỗi. Bạn thấy vì sao một bức tranh lại được đọc trái ngược như vậy?", [
   ("Vì người xem khác nhau", "Bạn thấy vì mỗi người xem mang theo cách nghĩ riêng.", None),
   ("Vì họa sĩ cố ý", "Bạn thấy vì họa sĩ cố ý để mở.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó chính là sức hút của bức tranh.", None),
 ], fb="Sự phức tạp của biểu tượng tạo ra rất nhiều cách hiểu qua nhiều thế kỷ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như câu chuyện về niềm vui và cám dỗ. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như câu chuyện về niềm vui và cám dỗ. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại khu vườn", "Bạn muốn nhìn lại khu vườn, mình cùng quay về tấm giữa nhé.", b("BRANCH_2B")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C9"]}),
   ("Mặt ngoài vẽ gì?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Vườn Địa Đàng?", "", q("Q3D.2_C"), {"context": ["C3"]}),
   ("Khu vườn ở giữa?", "", q("Q3D.2_D"), {"context": ["C4", "C5"]}),
   ("Địa ngục và Người-cây?", "", q("Q3D.2_E"), {"context": ["C6", "C7"]}),
   ("Nhạc cụ ở địa ngục?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Cách đọc ba tấm?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bosch vẽ khi khoảng 40 đến 60 tuổi; tranh từng treo ở cung điện nhà Nassau ở Brussels, nay ở Prado. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó quý hơn", "Bạn thấy bức tranh quý hơn.", S4),
   ("Có, thấy nó táo bạo hơn", "Bạn thấy bức tranh táo bạo hơn khi treo trong cung điện.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bức tranh từng ở đâu giúp mình hiểu người xem thời ấy."),
 "Q3D.2_B": Q("Mặt ngoài là trái đất trong quả cầu trong suốt, chưa có người và vật, Chúa nhỏ xíu ở góc trên. Bạn thấy mở bức tranh ra giống gì?", [
   ("Như mở thế giới", "Bạn thấy như mở cả thế giới.", S4),
   ("Như mở hộp quà", "Bạn thấy như mở một hộp quà.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, thử tưởng tượng là đủ.", S4),
 ], fb="Câu chuyện bắt đầu từ trước khi có con người."),
 "Q3D.2_C": Q("Tấm trái: Chúa trao Eva cho Adam; thỏ là sự sinh sôi, cây long huyết là sự sống đời đời; hươu cao cổ, voi từ sách du ký. Bạn có muốn nhìn lại tấm trái không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về vườn Địa Đàng nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Tấm giữa không có Chúa; con người tự do vui đùa giữa trái cây khổng lồ; người ta vẫn tranh cãi đó là lời răn hay thiên đường đã mất. Bạn có muốn nhìn lại tấm giữa không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về khu vườn nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một câu hỏi chưa có lời đáp làm bức tranh sống mãi."),
 "Q3D.2_E": Q("Địa ngục của Bosch có nhiều thứ đời thường; Người-cây có thể là chân dung tự họa của ông. Bạn có muốn nhìn lại Người-cây không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Người-cây nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Họa sĩ có thể đã tự vẽ mình vào địa ngục."),
 "Q3D.2_F": Q("Người bị đóng đinh vào đàn hạc, đàn luýt; dàn hợp xướng hát giữa địa ngục; dục vọng từng được gọi là 'âm nhạc của xác thịt'. Bạn thấy chi tiết nào ám ảnh nhất?", [
   ("Đàn hạc", "Bạn thấy đàn hạc ám ảnh nhất.", None),
   ("Dàn hợp xướng", "Bạn thấy dàn hợp xướng ám ảnh nhất.", None),
   ("Đàn quay", "Bạn thấy đàn quay ám ảnh nhất.", None),
 ], fb="Âm nhạc biến từ niềm vui thành hình phạt.", d=S4),
 "Q3D.2_G": Q("Ba tấm đọc từ trái sang phải, như hai tam liên họa lớn khác của Bosch; nội dung quá táo bạo nên tranh khó được làm cho nhà thờ. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Cách kể ba hồi", "Bạn thấy cách kể ba hồi đáng nhớ nhất.", S4),
   ("Sự táo bạo", "Bạn thấy sự táo bạo đáng nhớ nhất.", S4),
   ("Những chi tiết", "Bạn thấy vô số chi tiết đáng nhớ nhất.", S4),
 ], fb="Bức tranh là một cuốn truyện ba chương."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt Adam", "Bạn nhìn từ Adam: vừa tỉnh dậy trong một thế giới mới.", None),
   ("Qua mắt người trong vườn", "Bạn nhìn từ một người ở tấm giữa: chỉ thấy niềm vui trước mắt.", None),
   ("Qua mắt Người-cây", "Bạn nhìn từ Người-cây: thấy cả hậu quả.", None),
   ("Qua mắt Bosch", "Bạn nhìn từ họa sĩ: dựng cả một thế giới để người xem tự suy nghĩ.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước thế giới kỳ ảo ấy cũng là một nguồn hiểu rất thật.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã nhìn vườn Địa Đàng với đài phun nước hồng, hươu cao cổ và voi.",
  "Bạn đã để ý đoàn người cưỡi thú quanh hồ tròn và những trái cây khổng lồ ở tấm giữa.",
  "Bạn nhớ Người-cây thân vỏ trứng vỡ, đầu đội kèn túi, gương mặt ngoảnh nhìn ra.",
  "Bạn đã nhìn đàn hạc, đàn quay khổng lồ biến thành hình phạt trong địa ngục âm nhạc.",
  "Bạn nhớ những con chim to hơn người và ánh sáng đi từ ngày sang đêm qua ba tấm.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
