"""Kịch bản Socratic: Chân dung tự họa trong áo lông thú (Albrecht Dürer).
Chạy: python content/paintings/durer-self-portrait/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Self-Portrait (Dürer, Munich)"
B = "Bayerische Staatsgemäldesammlungen: Selbstbildnis im Pelzrock (Inv. 537)"
BRIEF = {
 "title_vi": "Chân dung tự họa trong áo lông thú", "artist_vi": "Albrecht Dürer", "painting_type": "portrait",
 "figure_terms": "gương mặt nhìn thẳng, bàn tay, mái tóc xoăn và dòng chữ vàng của Dürer",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đôi mắt nhìn thẳng", "short": "Đôi mắt",
   "keywords": ["đôi mắt", "nhìn thẳng", "gương mặt", "chính diện", "đối xứng", "mặt nạ"]},
  {"id": "BRANCH_2B", "title": "Bàn tay", "short": "Bàn tay",
   "keywords": ["bàn tay", "ngón tay", "ban phép lành", "viền lông", "gân tay", "cử chỉ"]},
  {"id": "BRANCH_2C", "title": "Mái tóc xoăn", "short": "Mái tóc",
   "keywords": ["mái tóc", "tóc xoăn", "lọn tóc", "màu nâu", "râu", "từng sợi"]},
  {"id": "BRANCH_2D", "title": "Dòng chữ vàng", "short": "Dòng chữ",
   "keywords": ["dòng chữ", "chữ latinh", "tuổi 28", "chữ ký", "nuremberg", "màu vàng"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự nghiêm trang, tự tin và kín đáo của một gương mặt như mặt nạ"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng đối diện, bị nhìn thẳng như trước một hình thánh"},
                 "BRANCH_3C": {"title": "Họa sĩ và tài năng", "focus": "họa sĩ nhìn tài năng của mình như một món quà hay một niềm kiêu hãnh"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W + "; " + B,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "dürer", "alte pinakothek", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Albrecht Dürer, họa sĩ Phục Hưng người Đức, hoàn thành bức tranh đầu năm 1500, ngay trước sinh nhật tuổi 29. Đây là bức cuối trong ba bức chân dung tự họa sơn dầu của ông, và được xem là bức riêng tư, mang tính biểu tượng và phức tạp nhất. Tranh sơn dầu trên gỗ đoạn, 67,1 × 48,9 cm, nay ở Alte Pinakothek, München."},
  {"code": "C2", "topic": "Giống hình Chúa Kitô", "source": W, "certainty": "contested",
   "keywords": ["giống chúa kitô", "kiêu hãnh", "báng bổ", "tài năng", "thiên chúa ban", "ban phép lành"],
   "trigger_condition": "Hỏi vì sao Dürer trông giống Chúa Kitô",
   "content": "Bức tranh nổi tiếng vì giống những hình ảnh Chúa Kitô thời ấy: bàn tay như đang ban phép lành, ánh nhìn thẳng, tông màu nâu trầm. Có người coi đó là sự kiêu hãnh táo bạo, thậm chí báng bổ; có người lại hiểu đó là lời thừa nhận rằng tài năng nghệ thuật của ông do Thiên Chúa ban. Tranh Bắc Âu cuối Trung cổ hay vẽ Chúa nhìn thẳng ra người xem, râu ngắn, tóc nâu rẽ ngôi, và Dürer đã tự vẽ mình như vậy."},
  {"code": "C3", "topic": "Tư thế chính diện", "source": W,
   "keywords": ["chính diện", "vẽ nghiêng", "ba phần tư", "holbein", "tranh tôn giáo"],
   "trigger_condition": "Hỏi vì sao vẽ chính diện",
   "content": "Năm 1500, chân dung người thường vẽ chính diện là điều rất hiếm. Ở Ý, kiểu vẽ nghiêng đang được thay bằng kiểu xoay ba phần tư, vốn đã quen ở Bắc Âu từ khoảng năm 1420 và Dürer cũng dùng trong hai bức tự họa trước. Các họa sĩ còn tự hào vì vẽ được tư thế ba phần tư khó hơn; với người xem năm 1500, tư thế chính diện gợi tới tranh tôn giáo thời Trung cổ, nhất là hình Chúa Kitô."},
  {"code": "C4", "topic": "Gương mặt như mặt nạ", "source": W,
   "keywords": ["mặt nạ", "đối xứng", "nền đen", "màu nâu", "nội tâm", "không thời gian"],
   "trigger_condition": "Hỏi về gương mặt, cảm xúc của bức tranh",
   "content": "Gương mặt Dürer cứng và trang nghiêm như một chiếc mặt nạ, giấu đi những giằng xé bên trong. Bức tranh chính diện, nửa người, gần như đối xứng; không có phông cảnh, như đặt Dürer ra ngoài thời gian và không gian. Hai dòng chữ như lơ lửng trên nền đen, nhấn mạnh ý nghĩa biểu tượng. Màu nâu trên nền đen trơn tạo không khí trầm lắng, khác hẳn vẻ nhẹ nhàng của hai bức tự họa trước."},
  {"code": "C5", "topic": "Tuổi 28 và năm 1500", "source": W,
   "keywords": ["tuổi 28", "năm 1500", "trưởng thành", "anno domini", "bước ngoặt", "chữ ký ad"],
   "trigger_condition": "Hỏi chữ 'AD' nghĩa là gì, vì sao tuổi 28",
   "content": "Theo quan niệm thời Trung cổ về các giai đoạn đời người, tuổi 28 đánh dấu bước từ tuổi trẻ sang tuổi trưởng thành. Bức tranh vì thế ghi dấu một bước ngoặt của đời họa sĩ và của cả thiên niên kỷ: năm 1500 được đặt nổi bật ở bên trái, như một năm mở ra thời đại mới. Đặt ngay dưới năm 1500, chữ ký lồng 'AD' (Albrecht Dürer) còn được đọc như Anno Domini, 'năm của Chúa'."},
  {"code": "C6", "topic": "Dòng chữ Latinh", "source": W,
   "keywords": ["dòng chữ", "chữ latinh", "màu bất diệt", "conrad celtes", "nuremberg"],
   "trigger_condition": "Hỏi dòng chữ Latinh nói gì",
   "content": "Dòng chữ Latinh bên phải, do thư ký của học giả nhân văn Conrad Celtes soạn, có nghĩa: 'Ta, Albrecht Dürer người Nuremberg, đã tự vẽ mình bằng những màu sắc thích hợp [hoặc: bất diệt] ở tuổi hai mươi tám'. Dürer thuộc nhóm bạn bè của Celtes, và bức tranh có thể là một phần trong cuộc kỷ niệm bước sang thế kỷ mới của nhóm này."},
  {"code": "C7", "topic": "Mái tóc nâu và bàn tay", "source": W,
   "keywords": ["mái tóc", "tóc nâu", "vàng đỏ", "bàn tay cong", "chữ a", "chữ d"],
   "trigger_condition": "Hỏi về mái tóc, bàn tay",
   "content": "Dürer tự vẽ mình với mái tóc nâu như hình Chúa Kitô, dù ở các bức tự họa khác, tóc ông màu vàng đỏ. Nhà sử học nghệ thuật Joseph Koerner thấy gương mặt chính diện và bàn tay cong vào như lặp lại chữ 'A' và chữ 'D' lồng nhau trong chữ ký: 'không có gì ta thấy trong một bức tranh Dürer mà không phải của Dürer'."},
  {"code": "C8", "topic": "Những bức tự họa khác", "source": W,
   "keywords": ["tự họa khác", "louvre", "prado", "năm 1493", "năm 1498", "raphael"],
   "trigger_condition": "Hỏi Dürer còn vẽ chân dung tự họa nào khác",
   "content": "Dürer rất ý thức về hình ảnh của mình. Trước bức này, ông vẽ hai bức tự họa: năm 1493 (nay ở Louvre) và năm 1498, sau chuyến đi Ý đầu tiên (nay ở Prado); trong cả hai, ông khoe kiểu tóc, quần áo thời thượng và vẻ trẻ trung. Ông còn tự vẽ mình vào các tranh khác và nhiều bản vẽ; ít nhất mười hai hình tự họa còn lại, chưa kể bức vẽ màu ông gửi Raphael khoảng năm 1515, nay đã mất."},
  {"code": "C9", "topic": "Gương mặt thành hình Chúa", "source": W,
   "keywords": ["sebald beham", "tranh khắc gỗ", "hình chúa", "người đàn ông đau khổ", "ảnh hưởng"],
   "trigger_condition": "Hỏi bức tranh ảnh hưởng ra sao",
   "content": "Bức tranh theo sát quy ước tranh tôn giáo đến mức khoảng năm 1520, Sebald Beham dùng nó làm mẫu vẽ Chúa Kitô trong một tranh khắc gỗ; bản khắc ấy về sau có chữ ký Dürer rất lớn và được coi là của Dürer đến tận thế kỷ 19. Năm 1637, gương mặt này lại được dùng cho Chúa Kitô trong tranh của Johann Georg Vischer. Chính Dürer cũng vẽ Chúa với những nét giống mình trong các tác phẩm năm 1498 và 1503."},
  {"code": "C10", "topic": "Treo ở Nuremberg ba thế kỷ", "source": W + "; " + B,
   "keywords": ["hội đồng thành phố", "nuremberg", "năm 1805", "bavaria", "trưng bày công khai"],
   "trigger_condition": "Hỏi bức tranh từ đâu đến München",
   "content": "Dürer có lẽ đã tặng hoặc bán bức tranh cho hội đồng thành phố Nuremberg. Tranh có lẽ được trưng bày công khai liên tục ở Nuremberg từ trước khi ông mất năm 1528 cho đến năm 1805, khi được bán cho bộ sưu tập hoàng gia xứ Bavaria. Nay tranh ở Alte Pinakothek, München."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao Dürer trông giống Chúa Kitô?",
                     "Dòng chữ Latinh nói gì?", "Vì sao vẽ chính diện?"],
}

S1 = {
 "Q1": Q("Hãy nhìn bức tranh một lượt: một người đàn ông trẻ tóc dài xoăn nhìn thẳng ra, mặc áo viền lông thú, bàn tay đặt trên ngực, nền đen với hai dòng chữ vàng. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Nghiêm trang", "Bạn thấy sự nghiêm trang.", q("Q1.1_A")),
   ("Tự tin", "Bạn thấy sự tự tin.", q("Q1.1_B")),
   ("Bí ẩn", "Bạn thấy sự bí ẩn.", q("Q1.1_C")),
   ("Như tranh thánh", "Bạn thấy giống một bức tranh thánh.", q("Q1.1_D")),
   ("Bị nhìn thẳng", "Bạn thấy mình đang bị nhìn thẳng.", q("Q1.1_E")),
   ("Thán phục", "Bạn thán phục độ tỉ mỉ.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự nghiêm trang ấy đến từ đâu, theo bạn?", [
   ("Gương mặt không cười", "Bạn thấy nó ở gương mặt không cười.", b("BRANCH_2A")),
   ("Nền đen", "Bạn thấy nó ở nền đen trơn.", b("BRANCH_2E"), CL),
   ("Dòng chữ trang trọng", "Bạn thấy nó ở dòng chữ trang trọng.", b("BRANCH_2D")),
   ("Cử chỉ bàn tay", "Bạn thấy nó ở cử chỉ bàn tay.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm nguồn của sự nghiêm trang ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự tự tin ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ánh mắt", "Bạn thấy nó ở ánh mắt nhìn thẳng.", b("BRANCH_2A")),
   ("Mái tóc chăm chút", "Bạn thấy nó ở mái tóc được chăm chút.", b("BRANCH_2C")),
   ("Chữ ký to", "Bạn thấy nó ở chữ ký và dòng chữ.", b("BRANCH_2D")),
   ("Dáng ngồi thẳng", "Bạn thấy nó ở dáng ngồi thẳng, cân đối.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự tự tin ấy được vẽ ra thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bí ẩn ấy đến từ đâu, theo bạn?", [
   ("Gương mặt khó đoán", "Bạn thấy nó ở gương mặt khó đoán.", b("BRANCH_2A")),
   ("Chữ Latinh", "Bạn thấy nó ở dòng chữ Latinh khó đọc.", b("BRANCH_2D")),
   ("Bóng tối", "Bạn thấy nó ở bóng tối bao quanh.", b("BRANCH_2E"), CL),
   ("Bàn tay đặt ngực", "Bạn thấy nó ở bàn tay đặt trên ngực.", b("BRANCH_2B")),
 ], fb="Mình cùng lần theo sự bí ẩn ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Điều gì làm bạn thấy giống tranh thánh nhất?", [
   ("Mái tóc dài", "Bạn thấy nó ở mái tóc dài rẽ ngôi.", b("BRANCH_2C")),
   ("Bàn tay như ban phép", "Bạn thấy nó ở bàn tay như đang ban phép lành.", b("BRANCH_2B")),
   ("Đôi mắt nhìn thẳng", "Bạn thấy nó ở đôi mắt nhìn thẳng.", b("BRANCH_2A")),
   ("Sự cân đối", "Bạn thấy nó ở sự cân đối hoàn hảo.", b("BRANCH_2E"), CL),
 ], fb="Nhiều người cũng thấy như bạn.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác bị nhìn thẳng ấy làm bạn muốn làm gì?", [
   ("Nhìn lại vào mắt", "Bạn muốn nhìn lại vào mắt.", b("BRANCH_2A")),
   ("Nhìn sang chỗ khác", "Bạn muốn nhìn sang mái tóc.", b("BRANCH_2C")),
   ("Đọc dòng chữ", "Bạn muốn đọc dòng chữ để biết là ai.", b("BRANCH_2D")),
   ("Lùi lại", "Bạn muốn lùi lại nhìn cả bức.", b("BRANCH_2E"), CL),
 ], fb="Ánh nhìn thẳng là điều đặc biệt nhất của bức tranh này.", condition="Q1 == E"),
 "Q1.1_F": Q("Chi tiết nào làm bạn thán phục nhất?", [
   ("Từng lọn tóc", "Bạn thán phục từng lọn tóc.", b("BRANCH_2C")),
   ("Gân tay", "Bạn thán phục gân tay, nếp da.", b("BRANCH_2B")),
   ("Lông thú", "Bạn thán phục viền lông thú.", b("BRANCH_2E"), CL),
   ("Ánh mắt", "Bạn thán phục ánh mắt như sống.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn gần sự tỉ mỉ ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đôi mắt", "Bạn chọn đôi mắt, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Bàn tay", "Bạn chọn bàn tay, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Mái tóc", "Bạn chọn mái tóc, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Dòng chữ", "Bạn chọn dòng chữ vàng, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bức tranh và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gương mặt nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đôi mắt mở to", "Bạn để ý đôi mắt mở to.", q("Q2A.2_A")),
   ("Hai nửa giống nhau", "Bạn để ý hai nửa gương mặt giống nhau.", q("Q2A.2_A")),
   ("Đôi môi khép", "Bạn để ý đôi môi khép chặt.", q("Q2A.2_B")),
   ("Bộ râu", "Bạn để ý bộ râu tỉa gọn.", q("Q2A.2_C")),
 ], fb="Gương mặt là trung tâm của bức tranh."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt rồi đó: gương mặt chính diện, hai nửa gần như đối xứng; đôi mắt nâu mở to nhìn thẳng ra, sống mũi thẳng, môi khép, râu ria tỉa gọn ôm lấy cằm. Bạn thấy ánh mắt ấy thế nào?", [
   ("Sâu thẳm", "Bạn thấy sâu thẳm.", None),
   ("Nghiêm khắc", "Bạn thấy nghiêm khắc.", None),
   ("Buồn", "Bạn thấy hơi buồn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn vào từng con mắt nhé.", None),
 ], fb="Ánh nhìn thẳng ấy chưa từng có trong chân dung trước đó.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Thời ấy, chân dung người thường vẽ nghiêng hoặc xoay ba phần tư; nhìn thẳng chính diện gần như chỉ dành cho hình Chúa. Bạn nghĩ vì sao Dürer chọn nhìn thẳng?", [
   ("Để gây ấn tượng", "Bạn nghĩ để gây ấn tượng.", None),
   ("Để đối diện người xem", "Bạn nghĩ để đối diện người xem.", None),
   ("Để giống hình thánh", "Bạn nghĩ để giống hình thánh.", None),
 ], fb="Tư thế chính diện khiến người xem nghĩ ngay tới tranh tôn giáo.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi vì sao vẽ chính diện", "C3")),
 "Q2A.4_A": Q("Nếu Dürer có thể nghe bạn nói một câu lúc này, bạn muốn nói gì với ông?", [
   ("Ông nhìn gì vậy", "Bạn muốn hỏi ông đang nhìn gì.", None),
   ("Ông vẽ đẹp quá", "Bạn muốn khen ông vẽ đẹp.", None),
   ("Ông có kiêu không", "Bạn muốn hỏi ông có kiêu không.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có khi chỉ nhìn lại là đủ.", None),
 ], fb="Nói chuyện với nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Đôi môi khép chặt, gương mặt không cười, không buồn. Bạn thấy gương mặt ấy đang giấu điều gì không?", [
   ("Có, giấu cảm xúc", "Bạn thấy nó giấu cảm xúc.", None),
   ("Không, rất bình thản", "Bạn thấy nó rất bình thản.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, gương mặt ấy vốn khó đoán.", None),
 ], fb="Gương mặt được so với một chiếc mặt nạ.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi về gương mặt, cảm xúc của bức tranh", "C4")),
 "Q2A.3_B": Q("Có người nói gương mặt ấy như mặt nạ, giấu những giằng xé bên trong. Bạn thấy một người tự vẽ mình như mặt nạ là muốn gì?", [
   ("Giữ khoảng cách", "Bạn thấy ông muốn giữ khoảng cách.", None),
   ("Tỏ ra vững vàng", "Bạn thấy ông muốn tỏ ra vững vàng.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại đôi môi nhé.", None),
 ], fb="Một bức tự họa cũng là cách người ta muốn được nhìn thấy.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Râu ngắn, ria tỉa gọn, tóc rẽ ngôi giữa. Bạn thấy kiểu râu tóc ấy gợi tới hình ảnh nào?", [
   ("Hình Chúa Kitô", "Bạn thấy gợi tới hình Chúa Kitô.", None),
   ("Một nghệ sĩ", "Bạn thấy gợi tới một nghệ sĩ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm ở phần sau nhé.", None),
 ], fb="Tranh thời ấy hay vẽ Chúa với râu ngắn và tóc nâu rẽ ngôi.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi vì sao Dürer trông giống Chúa Kitô", "C2")),
 "Q2A.3_C": Q("Gương mặt này về sau được người khác dùng làm mẫu để vẽ Chúa Kitô. Bạn thấy điều đó thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Hơi kỳ", "Bạn thấy hơi kỳ.", None),
   ("Dễ hiểu", "Bạn thấy dễ hiểu vì quá giống.", None),
 ], fb="Một bản khắc gỗ dùng gương mặt ấy từng được tưởng là của Dürer suốt ba thế kỷ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh ảnh hưởng ra sao", "C9")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn bàn tay nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ngón tay chạm lông", "Bạn để ý ngón tay chạm vào viền lông.", q("Q2B.2_A")),
   ("Gân tay", "Bạn để ý gân tay nổi rõ.", q("Q2B.2_A")),
   ("Như đang ban phép", "Bạn để ý bàn tay như đang ban phép lành.", q("Q2B.2_B")),
   ("Áo lông thú", "Bạn để ý chiếc áo viền lông thú.", q("Q2B.2_C")),
 ], fb="Bàn tay là chi tiết thứ hai sau gương mặt."),
 "Q2B.2_A": Q("Mình đã phóng to bàn tay rồi đó: Bàn tay đưa lên giữa ngực, ngón trỏ và ngón giữa chạm vào viền lông nâu sẫm; gân tay, khớp ngón, nếp da hiện rõ dưới ánh sáng. Bạn thấy bàn tay ấy thế nào?", [
   ("Như thật", "Bạn thấy như thật.", None),
   ("Mảnh mai", "Bạn thấy mảnh mai.", None),
   ("Bí ẩn", "Bạn thấy bí ẩn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn các khớp ngón nhé.", None),
 ], fb="Đó là bàn tay của chính người họa sĩ.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Bàn tay của họa sĩ là công cụ làm ra tác phẩm. Bạn thấy Dürer đặt bàn tay ở ngay giữa ngực có ý gì?", [
   ("Khoe tay nghề", "Bạn thấy ông khoe tay nghề.", None),
   ("Tay và tim cùng chỗ", "Bạn thấy tay và tim ở cùng chỗ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Nhiều người đọc bức tranh như một bức chân dung về tài năng của người nghệ sĩ.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn tự vẽ mình, bạn sẽ để tay mình làm gì trong tranh?", [
   ("Cầm một món đồ", "Bạn sẽ cầm một món đồ yêu thích.", None),
   ("Đặt lên ngực", "Bạn sẽ đặt tay lên ngực như Dürer.", None),
   ("Giấu đi", "Bạn sẽ giấu tay đi.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Cử chỉ của bàn tay nói nhiều về một người.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Bàn tay đưa lên với hai ngón tay duỗi, giống cử chỉ ban phép lành trong tranh thánh. Bạn thấy đó là tình cờ hay cố ý?", [
   ("Cố ý", "Bạn thấy là cố ý.", None),
   ("Tình cờ", "Bạn thấy là tình cờ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, người ta vẫn bàn cãi điều này.", None),
 ], fb="Bàn tay như ban phép lành là một trong những điểm giống hình Chúa.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi vì sao Dürer trông giống Chúa Kitô", "C2")),
 "Q2B.3_B": Q("Có nhà nghiên cứu thấy gương mặt chính diện và bàn tay cong vào như lặp lại chữ 'A' và chữ 'D' trong chữ ký. Bạn thấy ý ấy thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Hơi gượng", "Bạn thấy hơi gượng.", None),
   ("Mình chưa nhìn ra", "Chưa nhìn ra cũng không sao, bạn thử so bàn tay với chữ D nhé.", None),
 ], fb="'Không có gì ta thấy trong một bức tranh Dürer mà không phải của Dürer.'", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về mái tóc, bàn tay", "C7")),
 "Q2B.2_C": Q("Chiếc áo khoác nâu viền lông thú dày, mềm. Bạn thấy chiếc áo nói gì về người mặc?", [
   ("Giàu có", "Bạn thấy người mặc giàu có.", None),
   ("Đứng đắn", "Bạn thấy người mặc đứng đắn.", None),
   ("Giản dị", "Bạn thấy chiếc áo khá giản dị.", None),
 ], fb="So với hai bức tự họa trước, ở đây Dürer bớt khoe quần áo thời thượng.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Trong hai bức tự họa trước, Dürer khoe kiểu tóc, quần áo thời thượng và vẻ trẻ trung. Ở đây ông trầm hơn hẳn. Bạn nghĩ điều gì đã thay đổi?", [
   ("Ông đã trưởng thành", "Bạn nghĩ ông đã trưởng thành.", None),
   ("Ông muốn được tôn trọng", "Bạn nghĩ ông muốn được tôn trọng hơn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, tuổi 28 được coi là bước ngoặt.", None),
 ], fb="Tuổi 28 được coi là lúc chuyển từ tuổi trẻ sang trưởng thành.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi Dürer còn vẽ chân dung tự họa nào khác", "C8")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn mái tóc nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Từng lọn xoăn", "Bạn để ý từng lọn tóc xoăn.", q("Q2C.2_A")),
   ("Ánh vàng", "Bạn để ý ánh vàng trên tóc.", q("Q2C.2_A")),
   ("Tóc rẽ ngôi", "Bạn để ý tóc rẽ ngôi giữa.", q("Q2C.2_B")),
   ("Tóc đổ hai bên", "Bạn để ý tóc đổ đều hai bên vai.", q("Q2C.2_C")),
 ], fb="Mái tóc được vẽ kỹ từng sợi."),
 "Q2C.2_A": Q("Mình đã phóng to mái tóc rồi đó: những lọn tóc dài xoăn tít, màu nâu ánh vàng, từng sợi được vẽ riêng, óng lên trên nền đen. Bạn thấy mái tóc ấy thế nào?", [
   ("Đẹp lộng lẫy", "Bạn thấy đẹp lộng lẫy.", None),
   ("Kỳ công", "Bạn thấy kỳ công.", None),
   ("Như thật", "Bạn thấy như sờ được.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đi theo một lọn tóc nhé.", None),
 ], fb="Mỗi lọn tóc được vẽ như một tác phẩm nhỏ.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Vẽ từng sợi tóc cần một bàn tay cực kỳ kiên nhẫn. Bạn nghĩ Dürer muốn người xem thấy điều gì qua mái tóc?", [
   ("Tay nghề của ông", "Bạn nghĩ ông muốn khoe tay nghề.", None),
   ("Vẻ đẹp của mình", "Bạn nghĩ ông muốn khoe vẻ đẹp.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Bức tranh vừa là chân dung, vừa là bằng chứng tay nghề.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn được chạm vào một lọn tóc trong tranh, bạn nghĩ nó sẽ mềm hay cứng?", [
   ("Mềm", "Bạn nghĩ nó mềm.", None),
   ("Hơi cứng", "Bạn nghĩ nó hơi cứng như được uốn.", None),
   ("Mượt", "Bạn nghĩ nó mượt.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Tưởng tượng cảm giác chạm làm bức tranh sống hơn.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Tóc màu nâu, rẽ ngôi giữa, đổ dài hai bên. Ở các bức tự họa khác, tóc Dürer màu vàng đỏ. Bạn nghĩ vì sao ở đây tóc lại nâu?", [
   ("Ánh sáng khác", "Bạn nghĩ do ánh sáng khác.", None),
   ("Để giống hình Chúa", "Bạn nghĩ để giống hình Chúa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm nhé.", None),
 ], fb="Hình Chúa thời ấy thường có tóc nâu rẽ ngôi.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về mái tóc, bàn tay", "C7")),
 "Q2C.3_B": Q("Một họa sĩ đổi cả màu tóc của mình để giống hình Chúa. Bạn thấy đó là sự kiêu hãnh hay lòng sùng kính?", [
   ("Kiêu hãnh", "Bạn thấy đó là sự kiêu hãnh.", None),
   ("Sùng kính", "Bạn thấy đó là lòng sùng kính.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
 ], fb="Câu hỏi ấy vẫn được bàn cãi.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Tóc đổ đều hai bên vai, gần như soi gương nhau. Bạn thấy sự đều đặn ấy tạo cảm giác gì?", [
   ("Cân bằng", "Bạn thấy cân bằng.", None),
   ("Trang nghiêm", "Bạn thấy trang nghiêm.", None),
   ("Hơi cứng", "Bạn thấy hơi cứng.", None),
 ], fb="Bức tranh gần như đối xứng hoàn toàn.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Gương mặt, mái tóc, đôi vai đều cân đối hai bên. Bạn thấy sự cân đối ấy làm bức tranh giống gì?", [
   ("Một biểu tượng", "Bạn thấy giống một biểu tượng.", None),
   ("Một tấm gương", "Bạn thấy giống một tấm gương.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử chia đôi bức tranh bằng mắt nhé.", None),
 ], fb="Sự đối xứng làm bức tranh trang nghiêm như một hình thánh.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn dòng chữ vàng bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chữ Latinh", "Bạn để ý những chữ Latinh.", q("Q2D.2_A")),
   ("Màu vàng", "Bạn để ý màu vàng trên nền đen.", q("Q2D.2_A")),
   ("Số XXVIII", "Bạn để ý con số La Mã XXVIII.", q("Q2D.2_B")),
   ("Chữ như lơ lửng", "Bạn để ý chữ như lơ lửng trong không gian.", q("Q2D.2_C")),
 ], fb="Dòng chữ cho biết người trong tranh là ai."),
 "Q2D.2_A": Q("Mình đã phóng to dòng chữ rồi đó: bốn dòng chữ Latinh màu vàng trên nền đen, nét chữ thanh, mở đầu bằng 'Albertus Durerus Noricus', kết thúc bằng 'anno XXVIII' và một nét gạch cong. Bạn thấy dòng chữ ấy thế nào?", [
   ("Trang trọng", "Bạn thấy trang trọng.", None),
   ("Đẹp như tranh", "Bạn thấy đẹp như một phần của tranh.", None),
   ("Khó hiểu", "Bạn thấy khó hiểu.", None),
   ("Mình không chắc", "Không chắc cũng không sao, mình dịch cho bạn ngay đây.", None),
 ], fb="Câu chữ nghĩa là: Ta, Albrecht Dürer người Nuremberg, đã tự vẽ mình bằng những màu sắc bất diệt ở tuổi 28.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi dòng chữ Latinh nói gì", "C6")),
 "Q2D.3_A": Q("Chữ Latinh có thể dịch là màu sắc 'thích hợp' hoặc 'bất diệt'. Bạn thích cách dịch nào hơn?", [
   ("Thích hợp", "Bạn thích 'thích hợp': khiêm tốn hơn.", None),
   ("Bất diệt", "Bạn thích 'bất diệt': đầy tự tin.", None),
   ("Cả hai", "Bạn thấy cả hai đều đúng một phần.", None),
 ], fb="Một chữ có hai nghĩa làm câu văn thêm sâu.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu bạn tự vẽ mình và được viết một dòng bên cạnh, bạn sẽ viết gì?", [
   ("Tên và tuổi", "Bạn sẽ viết tên và tuổi như Dürer.", None),
   ("Một câu nói", "Bạn sẽ viết một câu nói mình thích.", None),
   ("Không viết gì", "Bạn sẽ để trống.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Một dòng chữ là cách nói thẳng với người xem tương lai.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Con số XXVIII là 28: tuổi của Dürer. Bạn nghĩ vì sao ông ghi rõ tuổi mình?", [
   ("Để đánh dấu", "Bạn nghĩ để đánh dấu một mốc đời.", None),
   ("Để người sau biết", "Bạn nghĩ để người sau biết.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình kể thêm nhé.", None),
 ], fb="Thời ấy, tuổi 28 được coi là bước sang tuổi trưởng thành.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi vì sao tuổi 28", "C5")),
 "Q2D.3_B": Q("Bên trái đầu là con số năm vẽ tranh, bên phải là tuổi 28. Bạn thấy đặt hai mốc ấy hai bên gương mặt có ý nghĩa gì?", [
   ("Một khởi đầu mới", "Bạn thấy một khởi đầu mới.", None),
   ("Một lời tuyên bố", "Bạn thấy như một lời tuyên bố.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn dòng chữ bên trái nhé.", None),
 ], fb="Bức tranh ghi dấu bước ngoặt của đời họa sĩ và của cả thời đại.", d=b("BRANCH_3A")),
 "Q2D.2_C": Q("Hai dòng chữ như lơ lửng trên nền đen, không gắn vào vật gì. Bạn thấy cách đặt chữ ấy tạo cảm giác gì?", [
   ("Như lời tuyên bố", "Bạn thấy như một lời tuyên bố.", None),
   ("Như bia khắc", "Bạn thấy như chữ khắc trên bia.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn hai bên đầu nhân vật nhé.", None),
 ], fb="Chữ lơ lửng nhấn mạnh ý nghĩa biểu tượng của bức chân dung.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nền đen trơn, không phòng ốc, không phong cảnh. Bạn thấy Dürer đang ở đâu, vào lúc nào?", [
   ("Không ở đâu cả", "Bạn thấy ông không ở đâu cả.", None),
   ("Ở mọi lúc", "Bạn thấy ông như ở mọi thời.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, nền đen vốn không cho biết điều gì.", None),
 ], fb="Không có phông cảnh như đặt Dürer ra ngoài thời gian và không gian.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về gương mặt, cảm xúc của bức tranh", "C4")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả bức tranh nhé. Bạn thấy bố cục thế nào?", [
   ("Đối xứng", "Bạn thấy đối xứng.", None),
   ("Như hình tam giác", "Bạn thấy người như một hình tam giác vững chãi.", None),
   ("Chật khung", "Bạn thấy người chiếm gần hết khung.", None),
   ("Mình không chắc", "Không sao, bạn thử chia đôi tranh theo sống mũi nhé.", None),
 ], fb="Bức tranh nửa người, chính diện, gần như đối xứng hoàn toàn.", d=q("Q2E.2")),
 "Q2E.2": Q("Toàn bức là những màu nâu trầm trên nền đen. Bạn thấy bảng màu ấy tạo không khí gì?", [
   ("Trầm lắng", "Bạn thấy trầm lắng.", None),
   ("Ấm áp", "Bạn thấy ấm áp.", None),
   ("U buồn", "Bạn thấy u buồn.", None),
 ], fb="Tông nâu trầm cũng là tông màu thường thấy trong tranh tôn giáo.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng Dürer xoay mặt ba phần tư như trong các bức tự họa trước. Bạn thấy bức tranh sẽ khác đi thế nào?", [
   ("Bớt uy nghi", "Bạn thấy bớt uy nghi.", None),
   ("Gần gũi hơn", "Bạn thấy gần gũi hơn.", None),
   ("Không còn giống hình thánh", "Bạn thấy không còn giống hình thánh.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại ánh mắt nhé.", None),
 ], fb="Tư thế chính diện là quyết định quan trọng nhất của bức tranh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi vì sao vẽ chính diện", "C3")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt", "Bạn thấy gương mặt sáng nhất.", q("Q2E.3_A")),
   ("Bàn tay", "Bạn thấy bàn tay sáng nhất.", q("Q2E.3_B")),
   ("Mái tóc", "Bạn thấy mái tóc ánh lên nhiều nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_A")),
 ], fb="Ánh sáng chỉ rơi vào những nơi họa sĩ muốn ta nhìn.", _light_entry=True),
 "Q2E.3_A": Q("Gương mặt sáng nhất, nổi lên từ bóng tối. Bạn thấy ánh sáng ấy làm gương mặt thế nào?", [
   ("Như phát sáng", "Bạn thấy gương mặt như phát sáng.", None),
   ("Rõ từng nét", "Bạn thấy gương mặt rõ từng nét.", None),
   ("Như tượng", "Bạn thấy gương mặt như tượng.", None),
 ], fb="Gương mặt là điểm sáng đầu tiên mắt ta chạm tới.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Bàn tay sáng thứ hai, ngay dưới gương mặt. Bạn thấy hai điểm sáng ấy nối với nhau thế nào?", [
   ("Thành một đường thẳng", "Bạn thấy chúng nối thành một đường thẳng.", None),
   ("Như đầu và tay", "Bạn thấy như trí óc và bàn tay.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn từ mặt xuống tay nhé.", None),
 ], fb="Gương mặt và bàn tay là hai điểm nhấn của bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Mái tóc óng lên ánh vàng trên nền đen. Bạn thấy ánh vàng ấy làm gì cho bức tranh?", [
   ("Như một vầng sáng", "Bạn thấy như một vầng sáng quanh đầu.", None),
   ("Làm ấm bức tranh", "Bạn thấy nó làm ấm bức tranh.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn viền tóc trên nền đen nhé.", None),
 ], fb="Tóc đóng khung gương mặt như một khung tranh.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to bên trái đầu rồi đó: con số năm màu vàng viết ngay trên chữ ký: một chữ A lớn ôm lấy chữ D nhỏ bên dưới. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Một dấu mốc", "Bạn thấy nó thêm một dấu mốc thời gian.", None),
   ("Một chữ ký đẹp", "Bạn thấy nó là một chữ ký đẹp.", None),
   ("Một ý nghĩa ẩn", "Bạn đoán nó có ý nghĩa ẩn.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn bên trái đầu, ngang tầm mắt nhé.", None),
 ], fb="Đặt dưới con số năm ấy, chữ AD còn được đọc như Anno Domini, 'năm của Chúa'.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi chữ 'AD' nghĩa là gì", "C5")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đôi mắt nhìn thẳng và bàn tay như ban phép lành. Bạn thấy hai chi tiết cùng kể một câu chuyện thế nào?",
   "Nếu bàn tay buông xuống, không đưa lên ngực, bạn có còn thấy bức tranh giống hình thánh không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Gương mặt cứng như mặt nạ, mái tóc thì mềm mại, óng ả. Bạn thấy sự tương phản ấy nói gì về Dürer?",
   "Nếu tóc được vẽ màu vàng đỏ như thật, bạn nghĩ bức tranh có còn gợi hình Chúa không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Bàn tay của họa sĩ và dòng chữ 'tự vẽ mình bằng màu bất diệt'. Bạn thấy hai chi tiết ấy nói gì về tài năng?",
   "Nếu không có dòng chữ, bạn có biết đây là chân dung tự họa không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Ánh vàng của tóc và màu vàng của chữ cùng nổi trên nền đen. Bạn thấy chúng như cùng một thứ ánh sáng không?",
   "Nếu dòng chữ màu trắng thay vì vàng, bạn nghĩ cảm giác sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Gương mặt sáng nhất, ở chính giữa, nhìn thẳng ra. Bạn thấy bố cục ấy đặt người xem ở đâu?",
   "Nếu nền phía sau là một khung cửa sổ có phong cảnh, bạn nghĩ ánh mắt có còn mạnh như vậy không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Năm 1500 bên trái, tuổi 28 bên phải, gương mặt ở giữa. Bạn thấy bức tranh như một tấm bia kỷ niệm không?",
   "Nếu bỏ hai dòng chữ đi, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Nghiêm trang", "Bạn thấy sự nghiêm trang.", q("Q3A.2_A")),
   ("Tự tin", "Bạn thấy sự tự tin.", q("Q3A.2_B")),
   ("Kín đáo", "Bạn thấy sự kín đáo.", q("Q3A.2_C")),
   ("Thiêng liêng", "Bạn thấy sự thiêng liêng.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nghiêm trang, tự tin, kín đáo cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự nghiêm trang hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở gương mặt", "Bạn thấy nó ở gương mặt không cười.", None),
   ("Ở sự đối xứng", "Bạn thấy nó ở sự đối xứng.", None),
   ("Ở nền đen", "Bạn thấy nó ở nền đen trơn.", None),
 ], fb="Mọi thứ trong tranh đều tĩnh lặng.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự tự tin ấy làm bạn thấy thế nào?", [
   ("Ngưỡng mộ", "Bạn thấy ngưỡng mộ.", None),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu.", None),
   ("Được truyền cảm hứng", "Bạn thấy được truyền cảm hứng.", None),
 ], fb="Tự tin và kiêu hãnh đôi khi chỉ cách nhau một chút.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự tự tin rõ hơn. Đó là chi tiết nào?", [
   ("Ánh mắt", "Bạn chọn ánh mắt.", q("Q3A.4")),
   ("Dòng chữ 'bất diệt'", "Bạn chọn dòng chữ 'màu bất diệt'.", q("Q3A.4")),
   ("Tài năng trời ban", "Bạn chọn ý nghĩ tài năng như một món quà; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự kín đáo rõ nhất ở đâu, theo bạn?", [
   ("Ở đôi môi khép", "Bạn thấy nó ở đôi môi khép.", None),
   ("Ở gương mặt như mặt nạ", "Bạn thấy nó ở gương mặt như mặt nạ.", None),
   ("Ở bóng tối", "Bạn thấy nó ở bóng tối xung quanh.", None),
 ], fb="Gương mặt giấu đi những giằng xé bên trong.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự thiêng liêng đến từ đâu, theo bạn?", [
   ("Từ tư thế chính diện", "Bạn thấy nó từ tư thế chính diện.", None),
   ("Từ bàn tay", "Bạn thấy nó từ bàn tay như ban phép lành.", None),
   ("Từ ánh vàng", "Bạn thấy nó từ ánh vàng của tóc và chữ.", None),
 ], fb="Nhiều chi tiết gợi tới hình Chúa Kitô.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trên xuống dưới, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ uy nghi đến gần gũi", "Bạn thấy từ gương mặt uy nghi đến bàn tay gần gũi.", None),
   ("Từ sáng sang tối", "Bạn thấy từ sáng sang tối.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử nhìn chậm từ đầu xuống tay nhé.", None),
 ], fb="Gương mặt và bàn tay là hai cực của bức tranh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại đôi mắt", "Bạn muốn nhìn lại đôi mắt, mình cùng quay về gương mặt nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước ánh nhìn ấy.", b("BRANCH_3B")),
   ("Họa sĩ và tài năng", "Bạn chọn nghĩ về cách Dürer nhìn tài năng của mình.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Người ta vẫn bàn cãi: Dürer tự vẽ mình giống Chúa là kiêu hãnh, hay là thừa nhận tài năng do Thiên Chúa ban. Bạn nghiêng về cách đọc nào?", [
   ("Kiêu hãnh", "Bạn thấy đó là sự kiêu hãnh.", None),
   ("Lòng biết ơn", "Bạn thấy đó là lòng biết ơn tài năng được ban.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này đã mở suốt năm trăm năm.", None),
 ], fb="Bức tranh để ngỏ cả hai cách đọc.", d=q("Q3A.6"),
    **trig("Người dùng hỏi vì sao Dürer trông giống Chúa Kitô", "C2")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy ánh mắt ấy.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý mắt, người để ý tóc, người để ý dòng chữ.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng đối diện bức tranh, và Dürer nhìn thẳng vào bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người được hỏi", "Bạn thấy mình như người đang bị hỏi một điều gì.", q("Q3B.2_A")),
   ("Như người cầu nguyện", "Bạn thấy mình như đứng trước một hình thánh.", q("Q3B.2_B")),
   ("Như soi gương", "Bạn thấy như đang soi gương.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu ánh mắt ấy đang hỏi bạn một câu, bạn nghĩ đó là câu gì?", [
   ("Bạn là ai", "Bạn nghe nó hỏi bạn là ai.", None),
   ("Bạn thấy gì", "Bạn nghe nó hỏi bạn thấy gì.", None),
   ("Bạn có tin không", "Bạn nghe nó hỏi bạn có tin không.", None),
 ], fb="Ánh nhìn thẳng biến người xem thành người được nhìn.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Đứng trước một gương mặt giống hình thánh, bạn muốn cúi đầu hay nhìn lại?", [
   ("Cúi đầu", "Bạn muốn cúi đầu.", None),
   ("Nhìn lại", "Bạn muốn nhìn lại.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó là một cảm giác lạ.", None),
 ], fb="Tư thế chính diện vốn gắn với tranh để cầu nguyện.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Họa sĩ đã nhìn vào gương để tự vẽ mình. Bạn đang đứng đúng chỗ tấm gương ấy. Bạn thấy điều đó thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Hơi rợn", "Bạn thấy hơi rợn.", None),
   ("Gần gũi", "Bạn thấy gần gũi với họa sĩ.", None),
 ], fb="Người xem thế chỗ cho tấm gương của họa sĩ.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng Dürer bước ra khỏi khung tranh. Bạn nghĩ câu đầu tiên ông nói là gì?", [
   ("Năm nay là năm nào", "Bạn nghe ông hỏi năm nay là năm nào.", None),
   ("Tranh ta còn đẹp không", "Bạn nghe ông hỏi tranh còn đẹp không.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, có lẽ ông chỉ im lặng nhìn.", None),
 ], fb="Cho nhân vật cất lời là cách bước vào bức tranh từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Bức tranh từng treo công khai ở Nuremberg gần ba trăm năm, cho người dân thành phố ngắm. Bạn nghĩ người dân thời ấy nhìn nó thế nào?", [
   ("Tự hào", "Bạn nghĩ họ tự hào về người họa sĩ của thành phố.", None),
   ("Ngạc nhiên", "Bạn nghĩ họ ngạc nhiên.", None),
   ("Kính cẩn", "Bạn nghĩ họ kính cẩn như trước tranh thánh.", None),
 ], fb="Tranh ở Nuremberg từ trước năm 1528 cho đến năm 1805.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bức tranh từ đâu đến München", "C10")),
}

B3C = {
 "Q3C.1": Q("Một họa sĩ tự vẽ mình như một hình thánh. Bạn thấy Dürer nhìn tài năng của mình thế nào?", [
   ("Như một món quà", "Bạn thấy ông xem tài năng như một món quà được ban.", q("Q3C.2_A")),
   ("Như niềm kiêu hãnh", "Bạn thấy ông xem tài năng như niềm kiêu hãnh.", q("Q3C.2_B")),
   ("Như một trách nhiệm", "Bạn thấy ông xem tài năng như một trách nhiệm.", q("Q3C.2_C")),
 ], fb="Có cách đọc cho rằng bức tranh là lời thừa nhận tài năng do Thiên Chúa ban.",
    **trig("Người dùng hỏi vì sao Dürer trông giống Chúa Kitô", "C2")),
 "Q3C.2_A": Q("Nhớ lại một việc bạn làm giỏi mà thấy như được 'ban cho'. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra niềm vui khi làm giỏi một việc.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, người ta chụp ảnh tự sướng mỗi ngày. Bạn thấy bức tự họa của Dürer giống hay khác một tấm ảnh tự sướng?", [
   ("Giống", "Bạn thấy giống: đều muốn được nhìn thấy.", None),
   ("Khác", "Bạn thấy khác: Dürer nghiêm túc hơn nhiều.", None),
   ("Một phần", "Bạn thấy giống một phần.", None),
 ], fb="Dürer rất ý thức về hình ảnh của mình.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nếu tài năng là một trách nhiệm, bạn nghĩ Dürer thấy mình phải làm gì với nó?", [
   ("Vẽ thật đẹp", "Bạn nghĩ ông thấy phải vẽ thật đẹp.", None),
   ("Để lại cho đời", "Bạn nghĩ ông thấy phải để lại cho đời.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, dòng chữ 'màu bất diệt' có thể là một gợi ý.", None),
 ], fb="Một dòng chữ có thể mang cả một lời hứa.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như câu chuyện về họa sĩ và tài năng. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như câu chuyện về họa sĩ và tài năng. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại bàn tay", "Bạn muốn nhìn lại bàn tay, mình cùng quay về đó nhé.", b("BRANCH_2B")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C10"]}),
   ("Vì sao giống Chúa Kitô?", "", q("Q3D.2_B"), {"context": ["C2", "C3"]}),
   ("Gương mặt như mặt nạ?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Tuổi 28 và chữ AD?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Dòng chữ Latinh?", "", q("Q3D.2_E"), {"context": ["C6", "C7"]}),
   ("Những bức tự họa khác?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Gương mặt thành hình Chúa?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Dürer hoàn thành tranh đầu năm 1500, trước sinh nhật tuổi 29; tranh treo ở Nuremberg gần ba thế kỷ rồi về München. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó gắn với thành phố", "Bạn thấy bức tranh gắn với thành phố của họa sĩ.", S4),
   ("Có, thấy tuổi trẻ của ông", "Bạn thấy tuổi trẻ của họa sĩ.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bức tranh từ đâu đến giúp mình hiểu nó được quý thế nào."),
 "Q3D.2_B": Q("Tư thế chính diện, ánh nhìn thẳng, bàn tay như ban phép, tóc nâu rẽ ngôi: tất cả gợi hình Chúa Kitô; kiêu hãnh hay biết ơn vẫn còn bàn cãi. Bạn có muốn nhìn lại gương mặt không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đôi mắt nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Gương mặt cứng như mặt nạ, giấu giằng xé bên trong; không phông cảnh, như ngoài thời gian và không gian. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Mặt nạ", "Bạn thấy hình ảnh mặt nạ đáng nhớ nhất.", S4),
   ("Ngoài thời gian", "Bạn thấy ý 'ngoài thời gian' đáng nhớ nhất.", S4),
   ("Màu nâu trầm", "Bạn thấy màu nâu trầm đáng nhớ nhất.", S4),
 ], fb="Một gương mặt bình thản có thể chứa rất nhiều điều."),
 "Q3D.2_D": Q("Tuổi 28 là bước sang tuổi trưởng thành; năm 1500 mở ra thế kỷ mới; chữ AD còn là 'năm của Chúa'. Bạn có muốn nhìn lại dòng chữ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về dòng chữ vàng nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một con số có thể mang cả một thời đại."),
 "Q3D.2_E": Q("Dòng chữ: 'Ta, Albrecht Dürer người Nuremberg, tự vẽ mình bằng màu sắc thích hợp [bất diệt] ở tuổi 28'; tóc vẽ màu nâu dù thật ra vàng đỏ. Bạn có muốn nhìn lại mái tóc không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về mái tóc nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Chữ và hình cùng kể một câu chuyện."),
 "Q3D.2_F": Q("Hai bức tự họa trước, năm 1493 và 1498, khoe tóc, áo thời thượng và vẻ trẻ trung; ít nhất mười hai hình tự họa còn lại. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Sự thay đổi", "Bạn thấy sự thay đổi qua các bức đáng nhớ nhất.", None),
   ("Mười hai hình tự họa", "Bạn thấy con số mười hai đáng nhớ nhất.", None),
   ("Bức gửi Raphael", "Bạn thấy bức vẽ gửi Raphael đáng nhớ nhất.", None),
 ], fb="Dürer là một trong những họa sĩ tự vẽ mình nhiều nhất thời ấy.", d=S4),
 "Q3D.2_G": Q("Gương mặt Dürer từng được dùng làm mẫu vẽ Chúa Kitô trong một bản khắc gỗ, được tưởng là của Dürer đến thế kỷ 19. Theo bạn, điều đó nói gì?", [
   ("Bức tranh quá giống hình thánh", "Bạn thấy bức tranh quá giống hình thánh.", S4),
   ("Tên Dürer rất có giá", "Bạn thấy tên Dürer rất có giá.", S4),
   ("Cả hai", "Bạn thấy cả hai.", S4),
 ], fb="Hình ảnh đi một vòng: từ Chúa sang Dürer, rồi từ Dürer về lại Chúa."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt một linh mục", "Bạn nhìn từ một linh mục năm 1500: thấy một hình thánh quen thuộc.", None),
   ("Qua mắt một họa sĩ trẻ", "Bạn nhìn từ một họa sĩ trẻ: thấy một tay nghề để học theo.", None),
   ("Qua mắt Dürer lúc già", "Bạn nhìn từ chính Dürer nhiều năm sau: thấy mình của tuổi 28.", None),
   ("Qua mắt người dân Nuremberg", "Bạn nhìn từ người dân thành phố: thấy niềm tự hào chung.", None),
 ], fb="Đổi người nhìn thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người nhìn khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước ánh nhìn ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn gương mặt chính diện, đối xứng như mặt nạ, đôi mắt nhìn thẳng ra người xem.",
  "Bạn đã để ý bàn tay đặt trên ngực như đang ban phép lành, gân tay vẽ kỹ từng nét.",
  "Bạn nhớ mái tóc xoăn từng lọn, màu nâu như hình Chúa trong tranh thời ấy.",
  "Bạn đã đọc dòng chữ vàng: Dürer tự vẽ mình bằng màu sắc bất diệt ở tuổi 28.",
  "Bạn nhớ năm 1500 trên chữ ký AD, có thể đọc như 'năm của Chúa'.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
