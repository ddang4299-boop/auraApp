"""Kịch bản Socratic: Thợ săn trên tuyết (Pieter Bruegel the Elder). Chạy: python content/paintings/hunters-in-the-snow/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Hunters in the Snow"
BRIEF = {
 "title_vi": "Thợ săn trên tuyết", "artist_vi": "Pieter Bruegel the Elder", "painting_type": "landscape",
 "figure_terms": "những người thợ săn và dân làng",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Những người thợ săn trở về", "short": "Những người thợ săn",
   "keywords": ["thợ săn", "người đi săn", "đàn chó", "con chó", "con cáo", "ngọn giáo", "dấu chân", "lưng"]},
  {"id": "BRANCH_2B", "title": "Quán trọ và đống lửa", "short": "Quán trọ và đống lửa",
   "keywords": ["quán trọ", "đống lửa", "ngọn lửa", "tấm biển", "biển hiệu", "ngôi nhà bên trái", "khói"]},
  {"id": "BRANCH_2C", "title": "Mặt hồ đóng băng", "short": "Mặt hồ đóng băng",
   "keywords": ["mặt băng", "trượt băng", "hồ đóng băng", "người nhỏ", "trò chơi", "đóng băng"]},
  {"id": "BRANCH_2D", "title": "Thung lũng, cối xay và dãy núi", "short": "Thung lũng và dãy núi",
   "keywords": ["thung lũng", "dãy núi", "núi", "cối xay", "bánh xe", "ngôi làng", "nhà thờ", "dòng sông"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "không khí lạnh, mệt mỏi và yên ả của ngày đông"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng trên đồi cao, sau lưng những người thợ săn"},
                 "BRANCH_3C": {"title": "Một ngày đông của cả làng", "focus": "nhiều việc diễn ra cùng lúc: đi săn, làm việc, vui chơi"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh và bộ tranh các mùa", "source": W, "keywords": ["vẽ khi nào", "ai vẽ", "bộ tranh", "mấy bức", "ở đâu", "vienna"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Pieter Bruegel the Elder vẽ bức tranh bằng sơn dầu trên gỗ năm 1565. Đây là một bức trong bộ tranh về các thời điểm khác nhau trong năm; năm bức của bộ ấy còn đến ngày nay. Tranh thuộc bộ sưu tập của Bảo tàng Lịch sử Nghệ thuật (Kunsthistorisches Museum) ở Vienna, Áo. Tên khác của tranh là 'Những người thợ săn trở về'."},
  {"code": "C2", "topic": "Công việc của các tháng", "source": W, "keywords": ["tháng", "mùa", "công việc", "truyền thống", "tháng mấy"],
   "trigger_condition": "Hỏi vì sao vẽ cảnh này, cảnh ở tháng nào",
   "content": "Bộ tranh tiếp nối truyền thống 'công việc của các tháng' từ thời Trung cổ: mỗi thời điểm trong năm được vẽ bằng một việc quen thuộc ở nông thôn, và người xem thời Bruegel nhìn việc là hiểu đó là tháng nào. Cảnh này là giữa mùa đông, khoảng tháng Mười Hai hoặc tháng Một."},
  {"code": "C3", "topic": "Một chuyến đi săn không thành công", "source": W, "keywords": ["mệt", "con cáo", "săn được gì", "thất bại", "đàn chó gầy"],
   "trigger_condition": "Hỏi các thợ săn mang về được gì, vì sao họ trông mệt",
   "content": "Ba người thợ săn trở về cùng đàn chó. Nhìn dáng họ, chuyến đi không mấy thành công: họ lê bước mệt mỏi, đàn chó gầy gò cũng như mệt theo. Một người mang trên lưng xác một con cáo gầy, cho thấy họ săn được rất ít. Phía trước họ trên tuyết là dấu chân một con thỏ rừng, con vật đã thoát hoặc bị bỏ lỡ."},
  {"code": "C4", "topic": "Quán trọ và tấm biển hươu", "source": W, "keywords": ["tấm biển", "biển hiệu", "quán trọ", "hươu", "thánh hubert", "chữ"],
   "trigger_condition": "Hỏi về tấm biển, quán trọ bên trái",
   "content": "Trước một quán trọ, vài người lớn và một đứa trẻ đốt lửa ngoài trời, chuẩn bị thui một con lợn. Tấm biển trên cửa quán gần như sắp tuột khỏi móc; dòng chữ trên đó nghĩa là 'Đây là quán Hươu Vàng'. Hình trên biển vẽ thị kiến của thánh Hubert, hoặc thánh Eustace, vị thánh bảo trợ của thợ săn."},
  {"code": "C5", "topic": "Những con chim trên cây", "source": W, "certainty": "contested", "keywords": ["con chim", "quạ", "ác là", "điềm", "con chim bay"],
   "trigger_condition": "Hỏi về những con chim trong tranh",
   "content": "Bức tranh có nhiều con quạ đậu trên những cây trụi lá, và một con chim ác là bay ở khoảng giữa phía trên. Bruegel đôi khi dùng hai loài chim này để báo điềm xấu; trong văn hoá Hà Lan, chim ác là bị gắn với ma quỷ."},
  {"code": "C6", "topic": "Dãy núi không có thật ở quê", "source": W, "keywords": ["núi", "dãy núi", "đỉnh núi", "có thật không", "vùng đất thấp"],
   "trigger_condition": "Hỏi dãy núi phía xa có thật không",
   "content": "Thung lũng trong tranh có đáy phẳng, một dòng sông uốn khúc chảy qua; phía xa là những đỉnh núi nhọn lởm chởm. Những đỉnh núi như vậy không có ở Vùng Đất Thấp (Hà Lan, Flanders) nơi Bruegel sống: đây là phong cảnh được ghép lại, không phải một nơi có thật."},
  {"code": "C7", "topic": "Cối xay nước đóng băng", "source": W, "keywords": ["cối xay", "bánh xe", "đóng băng", "băng"],
   "trigger_condition": "Hỏi về cối xay nước",
   "content": "Ở góc phải là một cối xay nước; bánh xe của nó đứng im, bị băng giữ chặt. Cả dòng nước nuôi chiếc cối cũng đã đóng băng theo cái lạnh của mùa đông."},
  {"code": "C8", "topic": "Trò chơi trên băng", "source": W, "keywords": ["trò chơi", "trượt băng", "khúc côn cầu", "curling", "chơi gì"],
   "trigger_condition": "Hỏi mọi người trên mặt băng đang làm gì",
   "content": "Xa xa trên những mặt hồ đóng băng, người ta trượt băng, chơi một trò giống tiền thân của khúc côn cầu trên băng (bandy), chơi kolf (đánh gậy), và chơi eisstock, giống môn curling ngày nay. Họ được vẽ như những hình bóng nhỏ màu sẫm trên nền băng."},
  {"code": "C9", "topic": "Màu của một ngày đông lặng", "source": W, "keywords": ["màu", "trắng", "xám", "lạnh", "khói", "u ám"],
   "trigger_condition": "Hỏi về màu sắc, không khí của bức tranh",
   "content": "Ấn tượng chung là một ngày đông lặng, lạnh, nhiều mây: màu sắc chủ yếu là trắng và xám dịu, cây cối trụi lá, khói củi lơ lửng trong không khí."},
  {"code": "C10", "topic": "Những mùa đông khắc nghiệt", "source": W, "certainty": "contested", "keywords": ["tiểu băng hà", "mùa đông khắc nghiệt", "khí hậu", "lạnh giá"],
   "trigger_condition": "Hỏi mùa đông thời ấy có lạnh như vậy không",
   "content": "Năm 1565 rơi vào thời kỳ bắt đầu của những mùa đông khắc nghiệt ở châu Âu, giai đoạn sau này được gọi là 'Tiểu Băng hà'. Bức tranh thường được nhắc tới khi người ta nói về những mùa đông ấy."},
  {"code": "C11", "topic": "Bức tranh trong đời sống hôm nay", "source": W, "keywords": ["thiệp giáng sinh", "phim", "thơ", "nổi tiếng", "solaris"],
   "trigger_condition": "Hỏi bức tranh nổi tiếng thế nào",
   "content": "Nhà sử học nghệ thuật Martin Kemp nhận xét rằng có lẽ không chủ đề 'đời thường' nào được in lên thiệp Giáng sinh nhiều hơn 'Thợ săn trên tuyết'. Nhà thơ William Carlos Williams viết một bài thơ về nó; bức tranh xuất hiện trong phim Solaris (1972) của Andrei Tarkovsky và Melancholia (2011) của Lars von Trier."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Những người thợ săn mang về được gì?",
                     "Tấm biển trước quán trọ ghi gì?", "Mọi người trên mặt băng đang chơi gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: những người thợ săn đi xuống dốc tuyết, hàng cây trụi lá, và cả một thung lũng trắng phía dưới. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Lạnh giá", "Bạn cảm được cái lạnh: tuyết dày, cây trụi lá, bầu trời xanh xám như đông cứng.", q("Q1.1_A")),
   ("Yên tĩnh", "Bạn cảm được sự yên tĩnh: không ai vội vàng, thung lũng trắng lặng như đang nín thở.", q("Q1.1_B")),
   ("Mệt mỏi", "Bạn để ý sự mệt mỏi: những người thợ săn cúi đầu bước, đàn chó lê theo sau.", q("Q1.1_C")),
   ("Rộng lớn, bao la", "Bạn thấy sự bao la: từ trên đồi nhìn xuống, cả thung lũng trải ra tới tận dãy núi xa.", q("Q1.1_D")),
   ("Ấm áp, thân quen", "Bạn thấy hơi ấm giữa trời đông: ngọn lửa trước quán, những mái nhà, người nô đùa trên băng.", q("Q1.1_E")),
   ("Như một câu chuyện", "Bạn thấy cả bức tranh như đang kể chuyện: ở đâu cũng có người đang làm một việc gì đó.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cái lạnh trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Tuyết dưới chân thợ săn", "Bạn thấy cái lạnh ở lớp tuyết dày, những bước chân lún xuống trên con dốc.", b("BRANCH_2A")),
   ("Mặt hồ đóng băng", "Bạn thấy cái lạnh ở mặt hồ: nước đã đóng thành băng xanh, đủ cứng cho người ta trượt lên.", b("BRANCH_2C")),
   ("Cối xay nước đóng băng", "Bạn để ý cối xay góc phải: bánh xe đứng im, băng treo thành từng dải.", b("BRANCH_2D")),
   ("Bầu trời xanh xám", "Bạn thấy cái lạnh trong màu trời: xanh xám, nặng, không có lấy một tia nắng.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem cái lạnh ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự yên tĩnh thường nằm ở những điều không chuyển động. Bạn thấy nó rõ nhất ở đâu?", [
   ("Thung lũng phủ tuyết", "Bạn thấy sự yên tĩnh ở thung lũng: làng mạc, sông, đồng ruộng đều phủ một lớp trắng.", b("BRANCH_2D")),
   ("Những người thợ săn lặng lẽ", "Bạn thấy những người thợ săn bước đi không nói một lời, chỉ có tiếng tuyết dưới chân.", b("BRANCH_2A")),
   ("Hàng cây", "Bạn để ý hàng cây trụi lá đứng thẳng, vài con chim đậu im trên cành.", b("BRANCH_2E"), CL),
   ("Những người nhỏ xíu trên băng", "Bạn thấy những hình người nhỏ trên băng như đang chuyển động không tiếng động.", b("BRANCH_2C")),
 ], fb="Mình cùng đi tìm nơi sự yên tĩnh ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác mệt mỏi thường hiện qua dáng người. Bạn thấy nó ở đâu?", [
   ("Dáng đi của thợ săn", "Bạn để ý dáng đi: lưng còng, đầu cúi, những bước chân nặng nề xuống dốc.", b("BRANCH_2A")),
   ("Đàn chó gầy", "Bạn để ý đàn chó: gầy, cúi đầu, lẽo đẽo theo sau chủ.", b("BRANCH_2A")),
   ("Những người làm việc bên đống lửa", "Bạn để ý những người bên đống lửa: cúi lưng làm việc giữa trời rét.", b("BRANCH_2B")),
   ("Cả khung cảnh nặng nề", "Bạn thấy cả khung cảnh nặng nề: bầu trời thấp, màu sắc trầm, như mùa đông kéo dài mãi.", b("BRANCH_2E"), CL),
 ], fb="Sự mệt mỏi có thể là chìa khoá để hiểu chuyến đi săn này.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự bao la trong tranh hiện ra khi mắt đi từ gần ra xa. Bạn thấy nó rõ nhất ở đâu?", [
   ("Dãy núi tuyết phía xa", "Bạn để ý dãy núi lởm chởm ở đường chân trời, xa tít sau thung lũng.", b("BRANCH_2D")),
   ("Thung lũng nhìn từ trên cao", "Bạn thấy mình như đứng trên đồi cao nhìn xuống cả thung lũng.", b("BRANCH_2E")),
   ("Những mặt hồ nối nhau", "Bạn để ý những mặt hồ đóng băng nối nhau, kéo mắt đi xa dần.", b("BRANCH_2C")),
   ("Con chim bay ngang trời", "Bạn để ý con chim sải cánh giữa trời, như đang bay qua cả thung lũng.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem bức tranh mở rộng không gian ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Giữa mùa đông vẫn có những chỗ ấm áp. Bạn thấy hơi ấm ở đâu?", [
   ("Ngọn lửa cháy rực", "Bạn để ý ngọn lửa trước quán trọ, đốm cam sáng nhất trong cả bức tranh.", b("BRANCH_2B")),
   ("Những người vui chơi trên băng", "Bạn thấy niềm vui ấm áp ở những người đang trượt băng, chơi đùa dưới hồ.", b("BRANCH_2C")),
   ("Ngôi làng có nhà thờ", "Bạn để ý ngôi làng: mái nhà phủ tuyết, nhà thờ, những ngôi nhà nép vào nhau.", b("BRANCH_2D")),
   ("Những người thợ săn sắp về tới nhà", "Bạn thấy những người thợ săn sắp về tới nhà, nơi có lửa và người thân.", b("BRANCH_2A")),
 ], fb="Mình cùng xem hơi ấm ấy nằm ở đâu giữa trời đông nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cả bức tranh như đang kể chuyện. Bạn muốn bắt đầu đọc từ đâu?", [
   ("Từ những người thợ săn", "Bạn bắt đầu từ những người thợ săn, nhân vật lớn nhất ở tiền cảnh.", b("BRANCH_2A")),
   ("Từ đống lửa bên trái", "Bạn bắt đầu từ đống lửa bên trái, nơi mấy người đang bận rộn.", b("BRANCH_2B")),
   ("Từ những người trên băng", "Bạn bắt đầu từ những người trên băng, mỗi hình nhỏ là một câu chuyện riêng.", b("BRANCH_2C")),
   ("Từ cả khung cảnh", "Bạn muốn nhìn cả khung cảnh trước, rồi mới đi vào từng câu chuyện.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo những câu chuyện nhỏ trong thung lũng nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Những người thợ săn", "Bạn chọn những người thợ săn, mình cùng đi theo họ xuống dốc nhé.", b("BRANCH_2A")),
   ("Quán trọ và đống lửa", "Bạn chọn góc trái, mình cùng nhìn quán trọ và những người bên đống lửa nhé.", b("BRANCH_2B")),
   ("Mặt hồ đóng băng", "Bạn chọn mặt hồ, mình cùng nhìn những người nhỏ xíu trên băng nhé.", b("BRANCH_2C")),
   ("Thung lũng và dãy núi", "Bạn chọn phía xa, mình cùng nhìn làng mạc, cối xay và dãy núi nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn hàng cây, màu trắng của tuyết và cách cả bức tranh được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh rộng.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn những người thợ săn đang đi xuống dốc nhé. Điều gì ở họ thu hút bạn đầu tiên?", [
   ("Dáng đi cúi đầu", "Bạn để ý dáng đi: lưng còng, đầu cúi, như đang chống lại cái lạnh.", q("Q2A.2_A")),
   ("Thứ họ mang trên lưng", "Bạn để ý thứ họ mang: ngọn giáo trên vai và một con vật treo trên lưng người đi đầu.", q("Q2A.2_B")),
   ("Đàn chó đi theo", "Bạn để ý đàn chó: hơn chục con, gầy, lẽo đẽo theo sau.", q("Q2A.2_C")),
   ("Hướng họ đang đi", "Bạn để ý hướng đi: họ đi xuống dốc, về phía ngôi làng dưới thung lũng.", q("Q2A.2_D")),
 ], fb="Những người thợ săn là nhân vật lớn nhất, nhưng gương mặt họ lại khuất đi."),
 "Q2A.2_A": Q("Bạn thử nhìn kỹ dáng đi của ba người thợ săn: lưng hơi còng, đầu cúi, bước chân lún trong tuyết. Dáng đi ấy cho bạn cảm giác gì?", [
   ("Mệt mỏi", "Bạn thấy sự mệt mỏi, như họ đã đi bộ rất lâu trong tuyết.", None),
   ("Buồn bã, thất vọng", "Bạn thấy sự thất vọng: những người trở về tay không thường bước như vậy.", None),
   ("Lạnh cóng", "Bạn thấy cái lạnh: họ co người lại, rụt vai, như muốn giữ chút hơi ấm.", None),
   ("Bình thường, chỉ đang đi", "Bạn thấy họ chỉ đang đi bình thường về nhà, và cảm nhận ấy cũng có điểm tựa.", None),
 ], fb="Dáng người là thứ kể chuyện rõ nhất khi gương mặt bị khuất.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Cả ba người thợ săn đều quay lưng về phía người xem, mình không thấy rõ mặt ai. Bạn nghĩ vì sao họa sĩ chọn cách ấy?", [
   ("Để mình đi theo họ", "Bạn thấy mình như người đi sau, cùng bước xuống dốc với họ.", None),
   ("Để họ thành người bất kỳ", "Bạn thấy không có gương mặt riêng, họ thành bất kỳ người dân nào trong một ngày đông.", None),
   ("Để mắt nhìn qua họ, xuống thung lũng", "Bạn thấy những tấm lưng như dẫn mắt người xem đi tiếp xuống thung lũng phía trước.", None),
 ], fb="Một nhân vật quay lưng thường mời người xem nhìn cùng hướng với họ.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho chuyến đi săn này một cái tên, bạn chọn tên nào?", [
   ("Ngày trở về tay trắng", "Bạn chọn \"ngày trở về tay trắng\", hợp với dáng đi nặng nề của họ.", None),
   ("Đường về nhà", "Bạn chọn \"đường về nhà\": dù săn được ít, phía trước vẫn là làng quê và đống lửa.", None),
   ("Một ngày đông như mọi ngày", "Bạn chọn \"một ngày đông như mọi ngày\": đi săn, trở về, cuộc sống vẫn tiếp tục.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến sau khi bạn nhìn thêm cả thung lũng.", None),
 ], fb="Đặt tên cho một khoảnh khắc là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử tìm xem những người thợ săn mang về những gì: trên vai là ngọn giáo, còn trên lưng người đi đầu có một con vật nhỏ. Bạn nghĩ chuyến săn có thành công không?", [
   ("Không, họ săn được rất ít", "Bạn thấy chuyến săn không thành công: chỉ một con vật nhỏ cho cả ba người.", None),
   ("Có một chút", "Bạn thấy họ không về tay trắng hẳn, ít nhất vẫn có một con vật.", None),
   ("Mình không nhìn rõ", "Không sao, con vật khá nhỏ; mình sẽ cho bạn nhìn gần ở câu tiếp theo.", None),
 ], fb="Thứ người thợ săn mang về là bằng chứng rõ nhất của cả chuyến đi.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi các thợ săn săn được gì", "C3")),
 "Q2A.3_B": Q("Mình đã phóng to lưng người thợ săn đi đầu trên màn hình rồi đó: thứ treo trên đó là một con cáo nhỏ. Cả ba người, cả đàn chó, chỉ mang về một con cáo. Bạn cảm thấy thế nào?", [
   ("Thương cho họ", "Bạn thấy thương: đi cả ngày trong giá rét mà chỉ được ngần ấy.", None),
   ("Hiểu vì sao họ mệt", "Bạn thấy con cáo nhỏ giải thích dáng đi nặng nề của họ.", None),
   ("Lo cho bữa ăn ở nhà", "Bạn nghĩ tới bữa ăn ở nhà: một con cáo gầy chẳng đủ cho cả nhà qua mùa đông.", None),
   ("Mình không chắc", "Không chắc cũng dễ hiểu; bạn có thể giữ cảm giác ấy khi đi tiếp.", None),
 ], fb="Một con vật nhỏ trên lưng có thể nói nhiều hơn cả một gương mặt.", d=q("Q2A.4_B")),
 "Q2A.4_B": Q("Ngay phía trước những người thợ săn, trên tuyết có những dấu chân nhỏ. Có người cho đó là dấu chân một con thỏ rừng đã chạy thoát. Bạn nghĩ chi tiết ấy thêm gì cho câu chuyện?", [
   ("Con mồi ở ngay đó mà họ không thấy", "Bạn thấy một chút trớ trêu: con mồi vừa đi qua ngay trước mặt họ.", None),
   ("Cuộc sống vẫn tiếp tục", "Bạn thấy con thỏ vẫn sống, như thiên nhiên vẫn tiếp tục dù con người mệt mỏi.", None),
   ("Mình không thấy dấu chân", "Không sao, dấu chân rất nhỏ; bạn thử nhìn mặt tuyết ngay dưới chân người đi đầu nhé.", None),
 ], fb="Những chi tiết nhỏ nhất trên tuyết cũng được Bruegel cài vào câu chuyện.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về dấu chân trên tuyết", "C3")),
 "Q2A.2_C": Q("Bạn thử nhìn đàn chó theo sau: chúng đi thế nào?", [
   ("Cúi đầu, lẽo đẽo", "Bạn thấy đàn chó cúi đầu lẽo đẽo, mệt như chủ của chúng.", None),
   ("Gầy gò", "Bạn để ý đàn chó gầy, sườn lộ rõ, như cũng đói qua mùa đông.", None),
   ("Có con còn hăng hái", "Bạn để ý vài con vẫn ngẩng đầu, chạy lên trước, chưa chịu mệt.", None),
 ], fb="Đàn chó là tấm gương phản chiếu tâm trạng của những người thợ săn.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu đàn chó đang nhảy nhót, vẫy đuôi vui vẻ, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Chuyến săn sẽ có vẻ thành công", "Bạn thấy chỉ cần đàn chó vui là chuyến săn đã có vẻ khác hẳn.", None),
   ("Không khí sẽ ấm hơn", "Bạn thấy không khí sẽ ấm hơn, bớt nặng nề giữa trời đông.", None),
   ("Mình nghĩ không khác mấy", "Bạn thấy những người thợ săn vẫn là trung tâm, đàn chó chỉ góp thêm một chút.", None),
 ], fb="Thay đổi một chi tiết nhỏ là cách hay để thấy vai trò của nó.", d=b("BRANCH_3A")),
 "Q2A.2_D": Q("Những người thợ săn đang ở trên đồi cao, đi xuống về phía ngôi làng. Bạn nghĩ điều gì đang chờ họ ở dưới kia?", [
   ("Một đống lửa ấm", "Bạn nghĩ tới đống lửa và hơi ấm trong nhà sau một ngày giá rét.", None),
   ("Gia đình", "Bạn nghĩ tới gia đình đang chờ họ về, dù chuyến săn chẳng được bao nhiêu.", None),
   ("Những việc khác của mùa đông", "Bạn nghĩ tới những việc khác vẫn phải làm: củi lửa, chăm gia súc, giữ ấm.", None),
 ], fb="Hướng đi của nhân vật thường là hướng câu chuyện đi tiếp.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Từ chỗ những người thợ săn đứng, cả thung lũng trải ra phía dưới. Bạn có thấy mình đang đứng cùng họ trên đồi không?", [
   ("Có, như đi ngay sau họ", "Bạn thấy mình như người thứ tư trong nhóm, đứng trên đồi nhìn xuống.", b("BRANCH_3B")),
   ("Mình đứng cao hơn họ", "Bạn thấy mình đứng còn cao hơn, như một con chim nhìn từ trên xuống.", b("BRANCH_3B")),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn từ con dốc xuống tới mặt hồ, xem mắt mình đang ở đâu nhé.", b("BRANCH_3B")),
 ], fb="Bức tranh đặt người xem ở một chỗ đứng rất đặc biệt."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn góc trái, trước cửa quán trọ nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Tấm biển treo lệch", "Bạn để ý tấm biển trước cửa quán: treo lệch, như sắp rơi.", q("Q2B.2_A")),
   ("Ngọn lửa cháy rực", "Bạn để ý ngọn lửa: đốm màu cam rực rỡ giữa tuyết trắng.", q("Q2B.2_B")),
   ("Những người đang làm việc", "Bạn để ý những người quanh đống lửa: cúi lưng, tay bận rộn.", q("Q2B.2_B")),
   ("Ngôi nhà phủ tuyết", "Bạn để ý ngôi nhà: mái dốc phủ tuyết, cửa sổ nhỏ, tường gạch.", q("Q2B.2_C")),
 ], fb="Góc quán trọ là nơi đời sống ấm áp nhất trong bức tranh."),
 "Q2B.2_A": Q("Mình đã phóng to tấm biển trước cửa quán trọ trên màn hình rồi đó: nó chỉ còn bám vào một bên móc, treo lệch hẳn đi. Chi tiết ấy gợi cho bạn điều gì?", [
   ("Quán đã cũ, ít được chăm sóc", "Bạn thấy một quán trọ cũ, không ai sửa tấm biển sắp rơi.", None),
   ("Gió đông rất mạnh", "Bạn nghĩ gió mùa đông đã làm tấm biển xô lệch.", None),
   ("Một điềm gì đó", "Bạn thấy tấm biển sắp rơi như một điềm báo nhỏ trong bức tranh.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn kỹ hình vẽ trên tấm biển nhé.", None),
 ], fb="Một tấm biển sắp rơi là chi tiết rất dễ bị bỏ qua.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi tấm biển ghi gì", "C4")),
 "Q2B.3_A": Q("Trên tấm biển có hình vẽ và dòng chữ, nghĩa là 'Đây là quán Hươu Vàng'. Một quán tên 'Hươu' ngay trên đường thợ săn trở về. Bạn thấy điều đó thế nào?", [
   ("Trớ trêu", "Bạn thấy một sự trớ trêu: thợ săn không săn được hươu, chỉ đi ngang quán mang tên hươu.", None),
   ("Rất hợp lý", "Bạn thấy hợp lý: quán ở làng có nhiều thợ săn thì đặt tên con thú họ mong săn được.", None),
   ("Mình muốn biết thêm", "Bạn muốn biết thêm về tấm biển, mình sẽ kể ở phần câu chuyện phía sau nhé.", None),
 ], fb="Tên một quán trọ có thể là một lời bình nho nhỏ của người vẽ.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết hình trên tấm biển là gì", b("BRANCH_3D"))),
 "Q2B.2_B": Q("Bạn thử nhìn những người quanh đống lửa: vài người lớn và một đứa trẻ, đang khơi lửa, mang đồ tới. Bạn nghĩ họ đang làm gì?", [
   ("Nấu ăn", "Bạn nghĩ họ đang nấu ăn ngoài trời.", None),
   ("Sưởi ấm", "Bạn nghĩ họ đang sưởi ấm giữa trời rét.", None),
   ("Chuẩn bị một việc lớn", "Bạn thấy họ đang chuẩn bị một việc gì đó cần nhiều lửa, nhiều người.", None),
 ], fb="Ngọn lửa giữa trời đông thường gắn với một công việc chung.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi những người bên đống lửa đang làm gì", "C4")),
 "Q2B.3_B": Q("Thật ra, họ đang chuẩn bị thui một con lợn, một việc của mùa đông ở làng quê. Ngọn lửa ấy là đốm màu ấm nhất trong tranh. Bạn thấy nó làm gì cho cả bức tranh?", [
   ("Làm bức tranh bớt lạnh", "Bạn thấy một đốm lửa đủ làm cả mùa đông bớt lạnh lẽo.", None),
   ("Kéo mắt về góc trái", "Bạn thấy màu cam kéo mắt mình về góc trái, rồi mới đi tiếp xuống thung lũng.", None),
   ("Đối lập với thợ săn", "Bạn thấy sự đối lập: thợ săn về tay không, còn ở đây mọi người đang chuẩn bị thịt.", None),
 ], fb="Một màu ấm giữa nền lạnh luôn có sức hút rất lớn.", d=q("Q2B.4_B")),
 "Q2B.4_B": Q("Những người bên đống lửa không nhìn những người thợ săn đi ngang qua. Bạn thấy điều đó nói gì?", [
   ("Ai cũng bận việc của mình", "Bạn thấy mỗi người bận một việc, cuộc sống mùa đông không có thời gian để ngơi.", None),
   ("Thợ săn về là chuyện thường", "Bạn thấy thợ săn trở về là chuyện hằng ngày, chẳng ai cần ngoái nhìn.", None),
   ("Hơi cô đơn", "Bạn thấy những người thợ săn hơi cô đơn khi chẳng ai chào đón.", None),
 ], fb="Những người không nhìn nhau trong tranh cũng kể một câu chuyện.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Ngôi nhà bên trái có mái dốc phủ tuyết, tường gạch, cửa sổ nhỏ. Bạn thấy nó gợi cảm giác gì?", [
   ("Ấm cúng", "Bạn thấy sự ấm cúng: một ngôi nhà vững chãi giữa trời tuyết.", None),
   ("Cũ kỹ", "Bạn thấy ngôi nhà cũ kỹ, tường gạch sẫm, mái trĩu tuyết.", None),
   ("Như che chở", "Bạn thấy ngôi nhà như che chở những người bên đống lửa khỏi gió.", None),
 ], fb="Ngôi nhà là thứ cho thấy con người đã sống quen với mùa đông.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Nếu bỏ góc quán trọ này đi, chỉ còn thợ săn và thung lũng, bạn nghĩ bức tranh mất đi điều gì?", [
   ("Mất hơi ấm", "Bạn thấy bức tranh sẽ mất đốm lửa duy nhất, lạnh hẳn đi.", None),
   ("Mất đời sống thường ngày", "Bạn thấy bức tranh mất đi cảnh người dân làm việc, chỉ còn phong cảnh.", None),
   ("Không mất nhiều", "Bạn thấy thợ săn và thung lũng vẫn đủ kể câu chuyện chính.", None),
 ], fb="Tưởng tượng bỏ một phần là cách để hiểu phần ấy làm gì.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn xuống những mặt hồ đóng băng dưới thung lũng nhé. Điều gì ở đây thu hút bạn đầu tiên?", [
   ("Những người trượt băng", "Bạn để ý những người đang trượt băng, nhỏ như những nét chấm.", q("Q2C.2_A")),
   ("Những trò chơi", "Bạn để ý có người cầm gậy, có người ném vật gì đó trên băng.", q("Q2C.2_B")),
   ("Màu xanh của băng", "Bạn để ý màu xanh lục nhạt của mặt băng, khác hẳn màu trắng của tuyết.", q("Q2C.2_C")),
   ("Có người bị ngã", "Bạn để ý vài người như đang ngã, đang chới với trên băng.", q("Q2C.2_A")),
 ], fb="Mặt hồ đóng băng là nơi đông người nhất trong bức tranh."),
 "Q2C.2_A": Q("Bạn thử nhìn kỹ những người nhỏ xíu trên băng: người trượt, người đứng, người như đang ngã. Họ cho bạn cảm giác gì?", [
   ("Vui vẻ", "Bạn thấy niềm vui: mùa đông với họ là mùa được chơi trên băng.", None),
   ("Nhộn nhịp", "Bạn thấy sự nhộn nhịp, đông người như một ngày hội.", None),
   ("Rất xa, như không nghe được tiếng", "Bạn thấy họ ở rất xa, vui mà lặng lẽ, như xem qua một tấm kính.", None),
 ], fb="Đứng trên đồi nhìn xuống, niềm vui dưới hồ hiện ra nhỏ bé mà sống động.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Những người trên băng được vẽ như những hình bóng sẫm màu, không có gương mặt. Bạn nghĩ vì sao họa sĩ vẽ họ như vậy?", [
   ("Vì họ ở rất xa", "Bạn thấy ở xa thì chỉ còn thấy dáng người, đúng như mắt mình nhìn thật.", None),
   ("Để nhìn rõ dáng điệu", "Bạn thấy hình bóng sẫm trên nền băng sáng làm từng dáng trượt, dáng ngã hiện rõ.", None),
   ("Để họ thành một đám đông chung", "Bạn thấy không ai riêng biệt, tất cả là đám đông vui chơi của làng.", None),
 ], fb="Một hình bóng đúng dáng có thể kể chuyện mà không cần chi tiết.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi những người trên băng được vẽ thế nào", "C8")),
 "Q2C.4_A": Q("Nếu được bước vào bức tranh, bạn muốn đứng trên đồi với thợ săn hay xuống chơi trên băng?", [
   ("Đứng trên đồi", "Bạn chọn đứng trên đồi, nhìn cả thung lũng một lượt cho trọn.", None),
   ("Xuống chơi trên băng", "Bạn chọn xuống hồ, hoà vào đám đông đang trượt băng.", None),
   ("Ngồi bên đống lửa", "Bạn chọn ngồi bên đống lửa trước quán, nơi ấm nhất.", None),
 ], fb="Chỗ mình muốn đứng trong tranh nói lên cảm xúc mình đang tìm.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bạn thử tìm những người đang chơi trò gì đó trên băng: có người cầm gậy dài, có người cúi ném vật gì xuống mặt băng. Bạn đoán họ đang chơi gì?", [
   ("Một trò đánh gậy", "Bạn đoán một trò đánh gậy, như đánh bóng trên băng.", None),
   ("Một trò ném", "Bạn đoán một trò ném vật trượt trên băng, ai gần đích nhất thì thắng.", None),
   ("Chỉ đang trượt chơi", "Bạn thấy họ chỉ trượt chơi, không có luật lệ gì.", None),
   ("Mình không nhìn rõ", "Không sao, họ rất nhỏ; bạn thử nhìn mặt hồ lớn ở giữa tranh nhé.", None),
 ], fb="Trò chơi trên băng là niềm vui riêng của mùa đông.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi họ đang chơi trò gì", "C8")),
 "Q2C.3_B": Q("Những trò chơi trên băng thời ấy là tiền thân của vài môn thể thao mùa đông ngày nay, như khúc côn cầu trên băng hay curling. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Bạn thấy thú vị: những trò chơi hơn bốn trăm năm trước vẫn còn sống tới hôm nay.", None),
   ("Mình thấy gần gũi hơn", "Bạn thấy người xưa bỗng gần gũi, vì họ cũng chơi như mình.", None),
   ("Mình quan tâm cảm xúc hơn", "Bạn quan tâm niềm vui của họ hơn là tên trò chơi.", None),
 ], fb="Trò chơi là nơi người xưa và người nay gặp nhau.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Mặt băng có màu xanh lục nhạt, khác với màu trắng của tuyết trên đồi. Bạn thấy màu ấy gợi gì?", [
   ("Cái lạnh của băng", "Bạn thấy màu xanh lạnh như chính lớp băng cứng.", None),
   ("Sự trong trẻo", "Bạn thấy sự trong trẻo, mặt băng như một tấm gương lớn.", None),
   ("Cùng màu với bầu trời", "Bạn để ý màu băng gần giống màu trời, như trời và đất soi vào nhau.", None),
 ], fb="Một màu lặp lại ở trời và đất giúp bức tranh liền một khối.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Bạn thử so màu mặt băng với màu bầu trời phía trên. Bạn thấy hai màu ấy liên hệ thế nào?", [
   ("Gần như giống nhau", "Bạn thấy trời và băng cùng một tông xanh xám, như phản chiếu nhau.", None),
   ("Băng sáng hơn trời", "Bạn thấy mặt băng sáng hơn, như chỗ ánh sáng đọng lại.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt trời rồi băng, xem chúng có cùng họ màu không nhé.", None),
 ], fb="Màu lặp lại là sợi chỉ nối các vùng xa nhau của bức tranh.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn ra phía xa: thung lũng, làng mạc, cối xay và dãy núi nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Cối xay nước góc phải", "Bạn để ý cối xay nước ở góc phải, với bánh xe phủ băng.", q("Q2D.2_A")),
   ("Dãy núi nhọn phía xa", "Bạn để ý dãy núi lởm chởm, trắng tuyết, ở đường chân trời.", q("Q2D.2_B")),
   ("Ngôi làng có nhà thờ", "Bạn để ý ngôi làng giữa thung lũng, với tháp nhà thờ nhỏ.", q("Q2D.2_C")),
   ("Dòng sông uốn khúc", "Bạn để ý dòng sông uốn quanh thung lũng, chạy về phía núi.", q("Q2D.2_C")),
 ], fb="Phía xa của bức tranh rộng như cả một vùng quê."),
 "Q2D.2_A": Q("Mình đã phóng to cối xay nước ở góc phải trên màn hình rồi đó: bánh xe đứng im, băng treo thành từng dải. Chi tiết ấy gợi cho bạn điều gì?", [
   ("Cái lạnh làm mọi thứ dừng lại", "Bạn thấy cái lạnh mạnh tới mức làm cả chiếc cối phải dừng.", None),
   ("Công việc cũng phải nghỉ", "Bạn thấy mùa đông là lúc công việc tạm ngưng, máy móc cũng nghỉ.", None),
   ("Một cảnh rất đẹp", "Bạn thấy những dải băng lấp lánh như trang trí cho chiếc cối.", None),
 ], fb="Một bánh xe đứng im kể về mùa đông rõ như một cái nhiệt kế.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về cối xay nước", "C7")),
 "Q2D.3_A": Q("Ngay cạnh chiếc cối đứng im, vẫn có người đi lại, có người trượt trên băng. Bạn thấy hai điều ấy đặt cạnh nhau thế nào?", [
   ("Máy dừng nhưng người vẫn sống", "Bạn thấy máy móc dừng lại nhưng con người vẫn tìm cách sống vui.", None),
   ("Một nhịp sống chậm lại", "Bạn thấy cả làng đi vào một nhịp sống chậm hơn của mùa đông.", None),
   ("Mình không thấy liên hệ", "Không sao, bạn thử nhìn cả góc phải một lượt, từ chiếc cối tới người trên băng nhé.", None),
 ], fb="Những đối lập nhỏ làm một khung cảnh tĩnh có nhịp sống.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử nhìn dãy núi phía xa: những đỉnh nhọn, dựng đứng, phủ tuyết. Bạn thấy chúng thế nào?", [
   ("Hùng vĩ", "Bạn thấy sự hùng vĩ, những đỉnh núi như bức tường trắng khép thung lũng lại.", None),
   ("Hơi lạ, như không thật", "Bạn thấy những đỉnh núi hơi lạ, nhọn quá, như trong truyện cổ tích.", None),
   ("Lạnh lẽo", "Bạn thấy cái lạnh lan tới tận chân trời, ngay cả núi cũng trắng xoá.", None),
 ], fb="Dãy núi là đường viền xa nhất của thế giới trong tranh.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Bruegel sống ở vùng Flanders, một vùng đất gần như bằng phẳng. Những đỉnh núi nhọn như vậy không có ở quê ông. Theo bạn, vì sao ông vẫn vẽ chúng vào?", [
   ("Để phong cảnh hùng vĩ hơn", "Bạn thấy dãy núi làm thung lũng thêm rộng, thêm bao la.", None),
   ("Vì ông từng thấy núi ở nơi khác", "Bạn nghĩ ông đã thấy những dãy núi ấy ở một chuyến đi xa và nhớ lại.", None),
   ("Để bức tranh như cả thế giới", "Bạn thấy ông muốn vẽ không chỉ một làng mà cả một thế giới mùa đông.", None),
 ], fb="Một phong cảnh ghép lại có thể thật hơn một phong cảnh chép lại.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi dãy núi có thật không", "C6")),
 "Q2D.2_C": Q("Giữa thung lũng có ngôi làng với tháp nhà thờ, những mái nhà phủ tuyết, một dòng sông uốn quanh. Bạn thấy ngôi làng ấy thế nào?", [
   ("Bình yên", "Bạn thấy một ngôi làng bình yên, nép mình trong tuyết.", None),
   ("Đông vui", "Bạn thấy làng đông người, nhà cửa san sát, người qua lại trên băng.", None),
   ("Xa xôi", "Bạn thấy ngôi làng như ở rất xa, nhỏ dần trong màn sương lạnh.", None),
 ], fb="Ngôi làng là nơi những người thợ săn đang trở về.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Càng ra xa, những ngôi nhà và cây cối càng nhỏ và mờ dần. Bạn thấy cách vẽ ấy giúp gì cho bức tranh?", [
   ("Tạo chiều sâu", "Bạn thấy nhờ nhỏ và mờ dần, thung lũng như sâu hun hút.", None),
   ("Giống mắt nhìn thật", "Bạn thấy đúng như khi mình đứng trên đồi nhìn ra xa.", None),
   ("Làm mắt đi xa dần", "Bạn thấy mắt mình được dẫn từng bước, từ gần ra xa.", None),
 ], fb="Gần to, xa nhỏ và mờ là cách tạo chiều sâu quen thuộc của tranh phong cảnh.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy mắt mình đi theo đường nào?", [
   ("Theo đường chéo từ trái xuống phải", "Bạn thấy một đường chéo: từ thợ săn trên đồi bên trái, xuống thung lũng bên phải.", None),
   ("Theo hàng cây", "Bạn thấy hàng cây trụi lá dẫn mắt từ trên đồi đi xuống.", None),
   ("Từ gần ra xa", "Bạn thấy mắt đi từ tiền cảnh lớn ra tới dãy núi nhỏ ở chân trời.", None),
   ("Mình không chắc", "Không sao, bạn thử đặt ngón tay ở chân người thợ săn rồi đi theo con dốc xuống nhé.", None),
 ], fb="Con dốc và hàng cây là những con đường cho mắt trong bức tranh.", d=q("Q2E.2")),
 "Q2E.2": Q("Hàng cây trụi lá đứng thành một hàng chéo dọc con dốc. Bạn thấy chúng làm gì cho bức tranh?", [
   ("Như những song cửa", "Bạn thấy hàng cây như những song cửa, mình nhìn thung lũng qua giữa chúng.", None),
   ("Như những nhịp đếm", "Bạn thấy những thân cây như nhịp đếm, đều đặn đưa mắt đi xuống.", None),
   ("Làm khung cảnh thêm lạnh", "Bạn thấy thân cây đen, cành trụi làm mùa đông thêm khắc nghiệt.", None),
 ], fb="Những thân cây sẫm màu giữ nhịp cho cả bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che nửa trái bức tranh, chỉ nhìn thung lũng bên phải. Khi không có thợ săn và quán trọ, bạn thấy thung lũng giống gì?", [
   ("Một tấm bưu thiếp mùa đông", "Bạn thấy một phong cảnh đẹp nhưng xa, như một tấm bưu thiếp.", None),
   ("Một thế giới thu nhỏ", "Bạn thấy một thế giới thu nhỏ, đầy những người tí hon.", None),
   ("Vắng đi câu chuyện", "Bạn thấy thiếu những người thợ săn thì thung lũng mất đi người kể chuyện.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Tách một nửa tranh ra giúp thấy hai nửa cần nhau thế nào.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Tuyết ở tiền cảnh", "Bạn thấy tuyết ở tiền cảnh trắng sáng nhất, nổi bật các hình người sẫm.", q("Q2E.3_A")),
   ("Mặt băng xanh nhạt", "Bạn thấy mặt băng sáng lên dưới thung lũng như một tấm gương.", q("Q2E.3_A")),
   ("Ngọn lửa bên trái", "Bạn thấy ngọn lửa là chỗ sáng ấm duy nhất giữa màu trắng lạnh.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn cả bức tranh nhé.", q("Q2E.3_C")),
 ], fb="Trong tranh mùa đông, chính tuyết là nguồn sáng.", _light_entry=True),
 "Q2E.3_A": Q("Trên nền tuyết trắng, người, chó và cây đều hiện lên như những hình sẫm màu. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Rõ ràng, sắc nét", "Bạn thấy mọi dáng người hiện rõ như hình cắt trên giấy trắng.", None),
   ("Lạnh lẽo", "Bạn thấy trắng và đen làm khung cảnh lạnh và khô hơn.", None),
   ("Như tranh in", "Bạn thấy bức tranh giống một bản in khắc gỗ, rõ nét và gọn.", None),
 ], fb="Tương phản sáng tối giúp người xem đọc được từng dáng người.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Ngọn lửa cam là màu ấm hiếm hoi giữa một bức tranh toàn trắng, xám và xanh. Bạn thấy nó làm gì?", [
   ("Như một trái tim ấm", "Bạn thấy ngọn lửa như trái tim ấm của cả khung cảnh lạnh.", None),
   ("Làm cái lạnh rõ hơn", "Bạn thấy có một đốm ấm, cái lạnh xung quanh càng rõ hơn.", None),
   ("Kéo mắt về góc trái", "Bạn thấy màu cam kéo mắt về góc trái, nơi có người đang làm việc.", None),
 ], fb="Một đốm màu ấm có thể giữ cân bằng cho cả bức tranh lạnh.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu sắc", "C9")),
 "Q2E.3_C": Q("Bạn thử nhìn kỹ bầu trời: một màu xanh xám, không mây trắng, không nắng. Bầu trời ấy cho bạn cảm giác gì?", [
   ("Nặng nề", "Bạn thấy bầu trời thấp và nặng, như sắp có thêm tuyết.", None),
   ("Lặng gió", "Bạn thấy một bầu trời lặng, không gió, không động.", None),
   ("Trong và lạnh", "Bạn thấy bầu trời trong và lạnh như băng.", None),
 ], fb="Màu trời quyết định không khí của cả một ngày đông.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về không khí ngày đông", "C9")),
 "Q2E.4": Q("Mình đã phóng to khoảng trời giữa tranh trên màn hình rồi đó: một con chim đen trắng đang sải cánh bay ngang thung lũng. Bạn nghĩ con chim ấy thêm gì cho bức tranh?", [
   ("Chuyển động giữa khung cảnh tĩnh", "Bạn thấy con chim là chuyển động hiếm hoi trên bầu trời lặng.", None),
   ("Cảm giác bao la", "Bạn thấy con chim bay ngang làm thung lũng như rộng thêm.", None),
   ("Một điềm gì đó", "Bạn thấy con chim đen trắng như một điềm báo nho nhỏ.", None),
   ("Mình không nhìn thấy nó", "Không sao, con chim khá nhỏ; bạn thử nhìn khoảng trời phía trên mặt hồ nhé.", None),
 ], fb="Những con chim trong tranh Bruegel thường không chỉ để trang trí.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về những con chim", "C5")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Thợ săn trở về gần như tay trắng, còn bên đống lửa người ta chuẩn bị thui lợn. Bạn thấy hai cảnh ấy nói gì với nhau?",
   "Nếu những người bên đống lửa quay ra chào thợ săn, bạn nghĩ cảm giác của bức tranh sẽ đổi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Trên đồi là những người mệt mỏi, dưới hồ là những người vui chơi. Bạn thấy hai nhóm ấy khác nhau thế nào?",
   "Theo bạn, những người thợ săn có muốn xuống chơi trên băng không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Bánh xe cối xay đứng im, còn người trên băng thì chuyển động. Bạn thấy mùa đông làm gì với công việc và niềm vui?",
   "Nếu mặt hồ chưa đóng băng, bạn nghĩ thung lũng sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Ngọn lửa là đốm ấm duy nhất giữa màu trắng xám. Bạn thấy nó cân bằng với phần còn lại thế nào?",
   "Nếu tô cả bức tranh bằng màu ấm như ngọn lửa, bạn nghĩ nó còn là mùa đông không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Những người thợ săn ở rất gần, dãy núi ở rất xa. Bạn thấy hai đầu ấy làm bức tranh rộng ra thế nào?",
   "Nếu không có dãy núi, chỉ có đồng bằng, bạn nghĩ cảm giác của những người thợ săn có khác không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Hàng cây dẫn mắt xuống thung lũng, rồi dòng sông dẫn mắt ra núi. Bạn thấy mắt mình đi một hành trình thế nào?",
   "Nếu không có hàng cây ở tiền cảnh, bạn nghĩ thung lũng có còn sâu như vậy không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Lạnh lẽo, khắc nghiệt", "Bạn thấy mùa đông khắc nghiệt: tuyết dày, cây trụi, bánh xe đóng băng.", q("Q3A.2_A")),
   ("Yên bình", "Bạn thấy sự yên bình: thung lũng lặng lẽ, làng mạc nép trong tuyết.", q("Q3A.2_B")),
   ("Mệt mỏi, buồn", "Bạn thấy nỗi mệt mỏi của những người thợ săn lan ra cả bức tranh.", q("Q3A.2_C")),
   ("Vui, ấm áp", "Bạn thấy niềm vui: ngọn lửa, người trượt băng, một mùa đông có tiếng cười.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: mệt trên đồi, vui dưới hồ, bận rộn bên đống lửa.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự khắc nghiệt hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở những người thợ săn", "Bạn thấy sự khắc nghiệt ở những người phải đi săn giữa giá rét mà về tay không.", None),
   ("Ở thiên nhiên", "Bạn thấy sự khắc nghiệt ở thiên nhiên: tuyết, băng, bầu trời nặng.", None),
   ("Ở chiếc cối đứng im", "Bạn thấy sự khắc nghiệt ở chiếc cối, khi cái lạnh làm cả máy móc ngừng lại.", None),
 ], fb="Sự khắc nghiệt của mùa đông được kể bằng cả người lẫn cảnh.", d=q("Q3A.4"),
    **trig("Người dùng hỏi mùa đông thời ấy có lạnh không", "C10")),
 "Q3A.2_B": Q("Sự yên bình đến từ đâu, theo bạn?", [
   ("Từ lớp tuyết phủ mọi thứ", "Bạn thấy tuyết như một tấm chăn trắng làm mọi thứ lặng đi.", None),
   ("Từ góc nhìn trên cao", "Bạn thấy đứng trên cao nhìn xuống, mọi việc đều nhỏ và êm.", None),
   ("Từ nhịp sống chậm", "Bạn thấy nhịp sống chậm lại của một ngôi làng mùa đông.", None),
 ], fb="Sự yên bình là một trong những lý do bức tranh được yêu thích.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác yên bình rõ hơn. Đó là chi tiết nào?", [
   ("Những mái nhà phủ tuyết", "Bạn chọn những mái nhà phủ tuyết, lặng lẽ dưới thung lũng.", q("Q3A.4")),
   ("Mặt băng xanh nhạt", "Bạn chọn mặt băng xanh nhạt, phẳng lặng như gương.", q("Q3A.4")),
   ("Khoảng trời lặng", "Bạn chọn khoảng trời lặng, chỉ một con chim bay qua; mình cùng nghĩ thêm về cả ngôi làng nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Nỗi mệt mỏi của những người thợ săn làm bạn cảm thấy thế nào?", [
   ("Đồng cảm", "Bạn thấy đồng cảm, ai cũng từng có một ngày cố gắng mà chẳng được gì.", None),
   ("Buồn", "Bạn thấy buồn cho họ, nhất là khi xung quanh mọi người đang vui.", None),
   ("Hiểu cuộc sống thời ấy", "Bạn thấy hiểu hơn cuộc sống vất vả của người nông thôn mùa đông.", None),
 ], fb="Đồng cảm với nhân vật là cách bức tranh chạm vào người xem.", d=q("Q3A.4"),
    **trig("Người dùng hỏi vì sao thợ săn mệt", "C3")),
 "Q3A.2_D": Q("Niềm vui hiện rõ nhất ở đâu, theo bạn?", [
   ("Trên mặt băng", "Bạn thấy niềm vui rõ nhất ở những người đang chơi trên băng.", None),
   ("Bên đống lửa", "Bạn thấy niềm vui ấm áp ở những người cùng làm việc bên lửa.", None),
   ("Trong cả ngôi làng", "Bạn thấy cả ngôi làng như đang sống vui với mùa đông.", None),
 ], fb="Niềm vui giữa mùa đông làm cái lạnh bớt đáng sợ.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trên đồi xuống thung lũng, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ mệt mỏi sang vui tươi", "Bạn thấy cảm xúc đi từ mệt mỏi trên đồi sang vui tươi dưới hồ.", None),
   ("Từ gần gũi sang xa xăm", "Bạn thấy cảm xúc đi từ gần gũi ở tiền cảnh sang xa xăm ở dãy núi.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ đồi xuống hồ một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc theo con dốc là đọc bức tranh như một câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại những người thợ săn", "Bạn muốn nhìn lại những người thợ săn, mình cùng quay lại con dốc nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đang đứng, trên đồi cao nhìn xuống.", b("BRANCH_3B")),
   ("Một ngày đông của cả làng", "Bạn chọn nhìn cả ngôi làng, mỗi người một việc trong cùng một ngày.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một mùa. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Cả một mùa đông", "Bạn thấy bức tranh giữ lại cả một mùa đông, với cái lạnh, công việc và trò chơi.", None),
   ("Một buổi chiều trở về", "Bạn thấy bức tranh giữ lại khoảnh khắc những người thợ săn trở về.", None),
   ("Cuộc sống của một ngôi làng", "Bạn thấy bức tranh giữ lại cuộc sống của cả một ngôi làng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh vẽ tháng nào, vì sao vẽ", "C2")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì mùa đông trong tranh rất rõ.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng sống qua mùa đông tuyết sẽ thấy khác người chưa từng thấy tuyết.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người thích thợ săn, người thích mặt băng, người thích ngọn lửa.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bức tranh đặt bạn đứng trên đồi cao, ngay sau lưng những người thợ săn, nhìn xuống cả thung lũng. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một người trong nhóm thợ săn", "Bạn thấy mình như người thứ tư, cùng trở về với họ.", q("Q3B.2_A")),
   ("Như một con chim trên cao", "Bạn thấy mình như con chim bay trên thung lũng, nhìn thấy mọi thứ.", q("Q3B.2_B")),
   ("Như một người khách lạ", "Bạn thấy mình như người khách lạ, lần đầu thấy ngôi làng này.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người thứ tư trong nhóm, điều đầu tiên bạn muốn làm khi về tới làng là gì?", [
   ("Ngồi bên đống lửa", "Bạn muốn ngồi ngay bên đống lửa, hơ tay cho ấm.", None),
   ("Về nhà nghỉ ngơi", "Bạn muốn về nhà nghỉ sau một ngày dài trong tuyết.", None),
   ("Xuống chơi trên băng", "Bạn muốn quên chuyến săn và xuống chơi trên băng với mọi người.", None),
 ], fb="Đặt mình vào nhân vật là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nhìn từ trên cao, bạn thấy cuộc sống ở thung lũng lớn hay nhỏ?", [
   ("Nhỏ bé", "Bạn thấy con người nhỏ bé giữa thiên nhiên mùa đông rộng lớn.", None),
   ("Rộng lớn", "Bạn thấy cuộc sống ở đây rộng lớn, nhiều người, nhiều việc.", None),
   ("Vừa nhỏ vừa lớn", "Bạn thấy mỗi người thì nhỏ, nhưng cả ngôi làng thì lớn.", None),
 ], fb="Nhìn từ trên cao làm mọi việc trở nên vừa nhỏ bé vừa trọn vẹn.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Là người khách lạ, bạn thấy ngôi làng này có chào đón mình không?", [
   ("Có", "Bạn thấy có ngọn lửa, có quán trọ, có người vui chơi: một nơi dễ chịu.", None),
   ("Không hẳn", "Bạn thấy chẳng ai ngẩng lên nhìn, mỗi người bận việc của mình.", None),
   ("Mình chưa biết", "Không sao, có lẽ phải bước xuống làng mới biết được.", None),
 ], fb="Cảm giác được chào đón hay không là một phần của cách mình nhìn tranh.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người thợ săn đi đầu có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Về tới nhà rồi", "Bạn nghe ông nói \"về tới nhà rồi\", một câu nhẹ nhõm sau ngày dài.", None),
   ("Hôm nay xui quá", "Bạn nghe ông nói \"hôm nay xui quá\", hợp với con cáo nhỏ trên lưng.", None),
   ("Mình không đoán được", "Một tấm lưng thì khó đoán lời, có lẽ ông để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh được vẽ từ dưới hồ nhìn lên, thấy những người thợ săn trên đồi cao. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Thợ săn sẽ trông oai hơn", "Bạn thấy nhìn từ dưới lên, những người thợ săn sẽ cao lớn và oai hơn.", None),
   ("Mất cảm giác bao la", "Bạn thấy sẽ mất cả thung lũng và dãy núi, mất cảm giác bao la.", None),
   ("Mình sẽ thành người trên băng", "Bạn thấy mình sẽ thành một người dân làng, không còn là người đứng ngoài.", None),
 ], fb="Tưởng tượng một chỗ đứng khác giúp thấy chỗ đứng hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Trong cùng một ngày đông: thợ săn trở về, người bên quán nhóm lửa, trẻ con và người lớn chơi trên băng. Bạn thấy bức tranh kể câu chuyện gì?", [
   ("Cuộc sống của một ngôi làng", "Bạn đọc ra cuộc sống của cả ngôi làng, mỗi người một việc.", q("Q3C.2_A")),
   ("Công việc và niềm vui", "Bạn đọc ra hai mặt của mùa đông: công việc vất vả và niềm vui trên băng.", q("Q3C.2_B")),
   ("Một tháng trong năm", "Bạn đọc ra một tháng mùa đông, như một trang trong cuốn lịch.", q("Q3C.2_C")),
 ], fb="Đọc nhiều cảnh cùng lúc là cách đọc một bức tranh Bruegel.",
    **trig("Người dùng hỏi bức tranh kể chuyện gì", "C2")),
 "Q3C.2_A": Q("Nhớ lại một mùa đông hay một mùa lạnh của bạn, cuộc sống lúc ấy có giống ngôi làng trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra: mùa lạnh nào người ta cũng quây quần, cũng vẫn tìm niềm vui.", None),
   ("Không, mình chưa thấy tuyết", "Bạn chưa từng thấy tuyết, nên bức tranh như mở ra một thế giới khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn bốn trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Trên đồi là công việc vất vả, dưới hồ là niềm vui. Bạn thấy hai điều ấy cân bằng thế nào?", [
   ("Cân bằng như cuộc sống", "Bạn thấy đúng như cuộc sống: có làm, có chơi.", None),
   ("Công việc nặng hơn", "Bạn thấy những người thợ săn lớn hơn, nên công việc vẫn nổi bật hơn.", None),
   ("Niềm vui đông hơn", "Bạn thấy người chơi đông hơn hẳn người làm.", None),
 ], fb="Một bức tranh có thể giữ được cả nỗi vất vả lẫn niềm vui.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Bức tranh thuộc một bộ tranh về các thời điểm trong năm. Nếu là một trang lịch, bạn nghĩ trang này dạy người xem điều gì về mùa đông?", [
   ("Mùa đông là mùa đi săn", "Bạn thấy trang lịch này nói: mùa đông là lúc đi săn, kiếm thịt.", None),
   ("Mùa đông là mùa quây quần", "Bạn thấy trang lịch này nói: mùa đông là lúc mọi người quây quần bên lửa.", None),
   ("Mùa đông cũng có niềm vui", "Bạn thấy trang lịch này nói: mùa đông lạnh mà vẫn có trò chơi.", None),
 ], fb="Bộ tranh các tháng là một cách người xưa ghi lại nhịp của một năm.", d=q("Q3C.6"),
    **trig("Người dùng hỏi về bộ tranh các tháng", "C1")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với câu chuyện ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một ngày của cả làng. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi các cảnh nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sống động hơn", "Bạn thấy bức tranh sống động hơn, một phong cảnh lặng giờ đầy người.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại mặt băng", "Bạn muốn nhìn lại mặt băng, mình cùng quay xuống hồ nhé.", b("BRANCH_2C")),
 ], fb="Đọc tranh như một ngày trọn vẹn thường làm nó đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Những người thợ săn mang về gì?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Tấm biển quán trọ nghĩa là gì?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Những con chim có ý nghĩa gì?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Dãy núi và cối xay?", "", q("Q3D.2_E"), {"context": ["C6", "C7"]}),
   ("Mọi người trên băng chơi gì?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Bức tranh nổi tiếng thế nào?", "", q("Q3D.2_G"), {"context": ["C10", "C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh là một trong năm bức còn lại của một bộ tranh về các thời điểm trong năm. Bạn thấy biết điều ấy có làm bạn nhìn bức tranh khác đi không?", [
   ("Có, như một trang của cả năm", "Bạn thấy bức tranh như một trang trong cả cuốn lịch của một năm.", S4),
   ("Mình tò mò những bức còn lại", "Bạn tò mò những mùa khác được vẽ thế nào, một câu hỏi rất đáng tìm hiểu.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình, dù có thuộc bộ nào.", S4),
 ], fb="Biết bức tranh thuộc một bộ giúp mình đoán ý người vẽ."),
 "Q3D.2_B": Q("Biết rằng cả nhóm chỉ mang về một con cáo gầy, bạn có muốn nhìn lại những người thợ săn không?", [
   ("Có", "Bạn muốn nhìn lại: mình cùng quay về con dốc với những người thợ săn nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Tấm biển 'Hươu Vàng' vẽ vị thánh bảo trợ của thợ săn, nhưng nó sắp tuột khỏi móc. Bạn thấy chi tiết ấy có ý gì không?", [
   ("Một lời bình hóm hỉnh", "Bạn thấy một lời bình hóm hỉnh: vị thánh của thợ săn cũng như đang ngã theo chuyến săn hỏng.", S4),
   ("Chỉ là một quán cũ", "Bạn thấy có thể đó chỉ là một quán cũ chưa sửa biển.", S4),
   ("Mình muốn nhìn lại tấm biển", "Bạn muốn nhìn lại: mình cùng quay về góc quán trọ nhé.", b("BRANCH_2B")),
 ], fb="Những chi tiết nhỏ của Bruegel thường để ngỏ nhiều cách hiểu."),
 "Q3D.2_D": Q("Những con quạ và con chim ác là đôi khi được Bruegel dùng như điềm xấu. Bạn thấy chúng có làm bức tranh buồn hơn không?", [
   ("Có, thêm chút u ám", "Bạn thấy những con chim sẫm màu làm bức tranh thêm chút u ám.", S4),
   ("Không, chúng chỉ là chim mùa đông", "Bạn thấy chúng chỉ là những con chim quen thuộc của mùa đông.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Một biểu tượng chỉ là một cách đọc, không phải cách duy nhất."),
 "Q3D.2_E": Q("Dãy núi được ghép từ nơi khác, còn chiếc cối đứng im vì băng. Bạn thấy bức tranh vừa thật vừa tưởng tượng như vậy có thú vị không?", [
   ("Rất thú vị", "Bạn thấy thú vị: một phong cảnh ghép lại mà vẫn thấy rất thật.", None),
   ("Mình thấy hơi bất ngờ", "Bạn bất ngờ khi biết dãy núi không có thật ở quê người vẽ.", None),
   ("Mình thích phần thật hơn", "Bạn thích những chi tiết đời thường như chiếc cối và ngôi làng hơn.", None),
 ], fb="Tranh phong cảnh thời ấy thường ghép thật và tưởng tượng.", d=S4),
 "Q3D.2_F": Q("Người trên băng chơi những trò giống khúc côn cầu và curling ngày nay. Bạn có muốn nhìn lại mặt băng không?", [
   ("Có", "Bạn muốn nhìn lại mặt băng, mình cùng quay xuống hồ nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Trò chơi là cầu nối giữa người xưa và người hôm nay."),
 "Q3D.2_G": Q("Bức tranh xuất hiện trên rất nhiều thiệp Giáng sinh, trong thơ và phim ảnh. Theo bạn, vì sao nó được yêu thích đến vậy?", [
   ("Vì ai cũng nhận ra mùa đông", "Bạn thấy ai nhìn cũng nhận ra mùa đông, không cần giải thích.", S4),
   ("Vì vừa buồn vừa ấm", "Bạn thấy bức tranh vừa có nỗi mệt mỏi vừa có hơi ấm, ai cũng tìm thấy mình.", S4),
   ("Vì có nhiều điều để tìm", "Bạn thấy càng nhìn càng thấy thêm người, thêm chuyện.", S4),
 ], fb="Một bức tranh được yêu thích lâu thường chạm vào điều ai cũng biết."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong làng để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt một đứa trẻ trên băng", "Bạn nhìn từ một đứa trẻ trên băng: mùa đông là mùa vui nhất trong năm.", None),
   ("Qua mắt người bên đống lửa", "Bạn nhìn từ người bên đống lửa: hôm nay có việc lớn phải làm cho xong.", None),
   ("Qua mắt một con chó", "Bạn nhìn từ một con chó: đói, lạnh, chỉ mong về tới nhà.", None),
   ("Qua mắt con chim trên trời", "Bạn nhìn từ con chim: cả ngôi làng chỉ là những chấm nhỏ trên nền trắng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một mùa đông khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác đứng trên đồi tuyết ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã đi cùng những người thợ săn xuống dốc, và để ý thứ ít ỏi họ mang về.",
  "Bạn đã dừng ở góc quán trọ, nơi có ngọn lửa ấm và tấm biển treo lệch.",
  "Bạn nhớ mặt hồ đóng băng với những người nhỏ xíu đang trượt và đang chơi.",
  "Bạn đã nhìn ra xa: ngôi làng, chiếc cối đứng im và dãy núi nhọn ở chân trời.",
  "Bạn nhớ con dốc, hàng cây và màu trắng của tuyết dẫn mắt đi khắp bức tranh.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
