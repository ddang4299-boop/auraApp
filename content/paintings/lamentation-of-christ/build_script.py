"""Kịch bản Socratic: Chúa Kitô chết (Than khóc Chúa Kitô) của Andrea Mantegna. Chạy: python content/paintings/lamentation-of-christ/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Lamentation of Christ (Mantegna)"
BRIEF = {
 "title_vi": "Chúa Kitô chết (Than khóc Chúa Kitô)", "artist_vi": "Andrea Mantegna", "painting_type": "figure",
 "figure_terms": "Chúa Kitô và ba người than khóc",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Thân thể trên phiến đá", "short": "Thân thể Chúa Kitô",
   "keywords": ["thân thể", "chúa kitô", "gương mặt", "nằm ngửa", "rút ngắn", "đầu", "ngực"]},
  {"id": "BRANCH_2B", "title": "Bàn chân và bàn tay có vết đinh", "short": "Các vết thương",
   "keywords": ["bàn chân", "bàn tay", "vết đinh", "vết thương", "lỗ đinh", "vết giáo"]},
  {"id": "BRANCH_2C", "title": "Ba người than khóc", "short": "Ba người than khóc",
   "keywords": ["người than khóc", "đức mẹ", "gioan", "mađalêna", "bà cụ", "khóc", "lau nước mắt"]},
  {"id": "BRANCH_2D", "title": "Phiến đá, khăn liệm và chiếc bình", "short": "Phiến đá và khăn liệm",
   "keywords": ["phiến đá", "khăn liệm", "tấm khăn", "chiếc bình", "đá xức dầu", "căn phòng"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "nỗi đau, sự tĩnh lặng và cảm giác không chạm tới được"},
                 "BRANCH_3B": {"title": "Đứng dưới chân", "focus": "người xem đứng ngay dưới chân, trước những vết thương"},
                 "BRANCH_3C": {"title": "Đúng hay đẹp", "focus": "Mantegna phá luật phối cảnh để tăng sức nặng của cảnh"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "brera", "milan", "mantegna"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Bức tranh của họa sĩ Phục Hưng Ý Andrea Mantegna, còn được gọi là 'Chúa Kitô chết', 'Chúa Kitô rút ngắn' hay 'Chúa Kitô chết và ba người than khóc'. Niên đại còn tranh cãi: tranh xong trong khoảng 1475–1501, có lẽ vào đầu những năm 1480. Tranh ở Phòng tranh Brera (Pinacoteca di Brera), Milan."},
  {"code": "C2", "topic": "Đề tài than khóc", "source": W, "keywords": ["than khóc", "đề tài", "thập giá", "vết đinh", "vết giáo"],
   "trigger_condition": "Hỏi bức tranh vẽ cảnh gì",
   "content": "'Than khóc Chúa Kitô' là đề tài phổ biến trong nghệ thuật Kitô giáo, vẽ lúc than khóc sau khi Chúa bị đóng đinh và được đưa xuống khỏi thập giá. Mantegna giữ những yếu tố quen thuộc: Đức Mẹ và thánh Gioan khóc bên cạnh, thân thể đặt trên Phiến đá Xức dầu. Tranh cho thấy vết đinh ở bàn chân, bàn tay, và mờ hơn là vết giáo ở cạnh sườn."},
  {"code": "C3", "topic": "Ấn tượng mạnh", "source": W, "keywords": ["rùng rợn", "ấn tượng", "màu nâu", "đơn sắc", "nhà xác", "chật hẹp"],
   "trigger_condition": "Hỏi vì sao bức tranh gây ấn tượng mạnh, về màu sắc",
   "content": "Bức tranh khác biệt và gây sốc. Nhà nghiên cứu Herbert von Einem gọi nó là 'gần như rùng rợn'. Những người than khóc hầu như không chạm vào thân thể. Tương phản sáng tối mạnh, màu nâu sẫm gần như đơn sắc làm cảnh thấm đẫm nỗi bi thương. Không gian trông chật, nhỏ, u tối, như một nhà xác."},
  {"code": "C4", "topic": "Góc nhìn từ dưới chân", "source": W, "keywords": ["góc nhìn", "rút ngắn", "dưới chân", "phối cảnh", "nhìn theo"],
   "trigger_condition": "Hỏi vì sao tranh vẽ từ phía chân",
   "content": "Nét đặc biệt nhất là góc nhìn rất gắt: khi treo ngang tầm mắt, người xem như đứng ngay dưới chân thân thể được vẽ rút ngắn. Phối cảnh còn tạo ảo giác gương mặt Chúa như dõi theo người xem khi họ đổi góc đứng. Người xem khó đoán được kích thước thật của thân thể; Hubert Schrade nói nó 'cho phép gần ngay bên cạnh nhưng từ chối mọi sự thân mật'."},
  {"code": "C5", "topic": "Đôi bàn chân bị thu nhỏ", "source": W, "keywords": ["bàn chân nhỏ", "sai phối cảnh", "tỷ lệ", "vì sao nhỏ"],
   "trigger_condition": "Hỏi vì sao bàn chân nhỏ, phối cảnh có đúng không",
   "content": "Mantegna thu nhỏ đôi bàn chân, vì nếu vẽ đúng kích thước chúng sẽ che phần lớn thân thể. Bức tranh không theo đúng hoàn toàn luật phối cảnh đường thẳng. Có nhiều giả thuyết: Paul Kristeller cho rằng đây là bài nghiên cứu góc nhìn từ dưới lên; Hans Jantzen cho rằng góc nhìn 'không thể có' ấy tạo kịch tính hơn là chính xác kỹ thuật; Joseph Manca cho rằng giữ đúng tỷ lệ sẽ làm mất kịch tính và sự đồng cảm."},
  {"code": "C6", "topic": "Người xem trước những vết thương", "source": W, "keywords": ["người xem", "nhớ", "vì sao chết", "không chạm được", "người đi ngang"],
   "trigger_condition": "Hỏi vì sao đặt người xem ngay dưới chân",
   "content": "Đứng ngang tầm mắt ở dưới chân, ngay trước những vết thương, người xem được mời nhớ tới lý do Chúa chết. Bức tranh gợi lại những câu khắc thời Trung cổ trên hình Chúa chịu nạn: 'Hãy nhìn đây, hỡi người đi ngang, vì chính ngươi là nguyên do nỗi đau của Ta'. Schrade nhận xét: 'Không người than khóc nào dám chạm vào thi thể, Ngài là Đấng không thể chạm tới'."},
  {"code": "C7", "topic": "Ba người than khóc", "source": W, "certainty": "contested", "keywords": ["ba người", "đức mẹ", "gioan", "mađalêna", "vẽ thêm"],
   "trigger_condition": "Hỏi ba người ở góc trái là ai",
   "content": "Ba người than khóc là Đức Mẹ Maria, thánh Gioan và thánh Maria Mađalêna. Họ đứng tách sang một bên, xa thân thể Chúa. Điều này dẫn đến tranh luận liệu họ có được vẽ thêm sau này hay không; Matteo Marangoni cho rằng họ 'không hợp' với phong cách Mantegna, nhưng ý kiến này không được nhiều người chấp nhận."},
  {"code": "C8", "topic": "Tư thế đặt chân về phía người xem", "source": W, "certainty": "contested", "keywords": ["tư thế", "chân trước", "kẻ thua", "ý nghĩa tư thế"],
   "trigger_condition": "Hỏi tư thế nằm chân hướng ra có ý nghĩa gì",
   "content": "Một hình người được vẽ chân hướng ra trước trong phối cảnh đôi khi tượng trưng cho kẻ đã thua trận, hay người gặp bất hạnh. Ở đây, Mantegna lại vẽ một nhân vật thiêng liêng nhất theo tư thế ấy."},
  {"code": "C9", "topic": "Bức tranh trong nhà Mantegna", "source": W, "keywords": ["nhà mantegna", "khi ông mất", "niên đại", "tranh cãi"],
   "trigger_condition": "Hỏi bức tranh thuộc về ai lúc đầu",
   "content": "Bức tranh được liệt kê trong số tài sản của Mantegna lúc ông mất. Vì vậy một số nhà nghiên cứu như Roberto Longhi xếp nó vào những tác phẩm cuối đời ông, trong khi những người khác như Henry Thode và Paul Kristeller cho rằng nó được vẽ sớm hơn."},
  {"code": "C10", "topic": "Một phiên bản khác", "source": W, "keywords": ["phiên bản", "bản sao", "không có người than khóc", "1941"],
   "trigger_condition": "Hỏi có bản khác của bức tranh không",
   "content": "Năm 1941, tạp chí Art in America công bố một phiên bản 'Chúa Kitô rút ngắn' được tìm thấy ở Mỹ, khác ở vài điểm, rõ nhất là không có những người than khóc."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao tranh vẽ từ phía chân?",
                     "Ba người ở góc trái là ai?", "Vì sao đôi chân nhỏ như vậy?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: thân thể nằm trên phiến đá, đôi bàn chân ngay trước mắt, và ba người khóc ở góc trái. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Đau buồn", "Bạn cảm được nỗi đau buồn: người đã mất, người ở lại khóc.", q("Q1.1_A")),
   ("Choáng ngợp", "Bạn thấy choáng: góc nhìn quá gần, quá lạ.", q("Q1.1_B")),
   ("Tĩnh lặng", "Bạn thấy sự tĩnh lặng của một căn phòng có người vừa mất.", q("Q1.1_C")),
   ("Lạnh lẽo", "Bạn thấy lạnh lẽo: màu xám nâu, phiến đá, tấm khăn.", q("Q1.1_D")),
   ("Thương cảm", "Bạn thấy thương cho thân thể đầy vết thương.", q("Q1.1_E")),
   ("Khó chịu", "Bạn thấy hơi khó chịu, như không muốn nhìn lâu.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Nỗi đau buồn trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Bà cụ lau nước mắt", "Bạn thấy nỗi buồn ở bà cụ áp khăn lau nước mắt.", b("BRANCH_2C")),
   ("Gương mặt nhắm mắt", "Bạn thấy gương mặt đã nhắm mắt, mệt mỏi.", b("BRANCH_2A")),
   ("Những vết đinh", "Bạn thấy nỗi đau ở những vết đinh trên tay chân.", b("BRANCH_2B")),
   ("Màu nâu xám", "Bạn thấy màu nâu xám làm cả bức tranh buồn.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem nỗi buồn ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Cảm giác choáng ngợp thường đến từ góc nhìn. Bạn thấy nó rõ nhất ở đâu?", [
   ("Đôi bàn chân", "Bạn thấy choáng vì đôi bàn chân ngay trước mặt.", b("BRANCH_2B")),
   ("Thân thể rút ngắn", "Bạn thấy thân thể bị rút ngắn, đầu như ở rất gần mà rất xa.", b("BRANCH_2A")),
   ("Phiến đá chĩa ra", "Bạn thấy phiến đá như chĩa thẳng ra phía mình.", b("BRANCH_2D")),
   ("Góc nhìn từ dưới chân", "Bạn thấy cả bố cục đặt mình ngay dưới chân.", b("BRANCH_2E")),
 ], fb="Mình cùng đi tìm vì sao góc nhìn ấy mạnh đến vậy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự tĩnh lặng thường nằm ở những thứ không chuyển động. Bạn thấy nó rõ nhất ở đâu?", [
   ("Tấm khăn liệm", "Bạn thấy sự tĩnh lặng ở tấm khăn phủ yên trên người.", b("BRANCH_2D")),
   ("Gương mặt nhắm mắt", "Bạn thấy gương mặt yên nghỉ.", b("BRANCH_2A")),
   ("Bàn tay buông lỏng", "Bạn thấy bàn tay buông lỏng trên tấm khăn.", b("BRANCH_2B")),
   ("Bóng tối xung quanh", "Bạn thấy bóng tối bao quanh làm căn phòng lặng đi.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nơi sự tĩnh lặng ấy bắt đầu nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cái lạnh trong tranh đến từ đâu, theo bạn?", [
   ("Màu nâu xám", "Bạn thấy cái lạnh ở màu nâu xám gần như đơn sắc.", b("BRANCH_2E"), CL),
   ("Phiến đá chĩa ra", "Bạn thấy cái lạnh của phiến đá cứng.", b("BRANCH_2D")),
   ("Làn da xám", "Bạn thấy làn da xám, không còn hơi ấm.", b("BRANCH_2A")),
   ("Ba người đứng xa", "Bạn thấy ba người than khóc đứng tách xa thân thể.", b("BRANCH_2C")),
 ], fb="Mình cùng xem cái lạnh ấy được vẽ ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự thương cảm thường bám vào một chi tiết. Bạn thấy nó ở đâu?", [
   ("Những vết đinh", "Bạn thấy thương khi nhìn những vết đinh.", b("BRANCH_2B")),
   ("Gương mặt nhắm mắt", "Bạn thấy thương gương mặt mệt mỏi.", b("BRANCH_2A")),
   ("Bà cụ lau nước mắt", "Bạn thấy thương người mẹ đang khóc.", b("BRANCH_2C")),
   ("Tấm khăn liệm", "Bạn thấy tấm khăn như lời từ biệt.", b("BRANCH_2D")),
 ], fb="Mình cùng xem sự thương cảm ấy đến từ đâu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác khó chịu cũng là một phản ứng thật. Điều gì làm bạn khó chịu nhất?", [
   ("Những vết đinh", "Bạn thấy khó chịu vì những vết thương quá rõ.", b("BRANCH_2B")),
   ("Góc nhìn từ dưới chân", "Bạn thấy khó chịu vì góc nhìn quá gần, không né được.", b("BRANCH_2E")),
   ("Làn da xám", "Bạn thấy khó chịu vì thân thể như thật sự đã chết.", b("BRANCH_2A")),
   ("Căn phòng chật", "Bạn thấy khó chịu vì không gian chật và tối.", b("BRANCH_2D")),
 ], fb="Có nhà nghiên cứu gọi bức tranh là 'gần như rùng rợn', nên cảm giác ấy là dễ hiểu.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Thân thể Chúa Kitô", "Bạn chọn thân thể trên phiến đá, mình cùng nhìn từ chân lên đầu nhé.", b("BRANCH_2A")),
   ("Các vết thương", "Bạn chọn bàn chân và bàn tay, mình cùng nhìn những vết đinh nhé.", b("BRANCH_2B")),
   ("Ba người than khóc", "Bạn chọn góc trái, mình cùng nhìn ba người than khóc nhé.", b("BRANCH_2C")),
   ("Phiến đá và khăn liệm", "Bạn chọn phiến đá, mình cùng nhìn tấm khăn và chiếc bình nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn góc nhìn rút ngắn và màu nâu xám nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn thân thể trên phiến đá nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt nhắm mắt", "Bạn để ý gương mặt nghiêng trên gối, mắt nhắm.", q("Q2A.2_A")),
   ("Thân thể rút ngắn", "Bạn để ý thân thể như bị nén lại từ chân lên đầu.", q("Q2A.2_B")),
   ("Làn da xám", "Bạn để ý làn da xám nhạt như đá.", q("Q2A.2_C")),
   ("Lồng ngực", "Bạn để ý lồng ngực và bụng được vẽ rất kỹ.", q("Q2A.2_B")),
 ], fb="Thân thể chiếm gần hết bức tranh, nhưng được vẽ từ một góc rất lạ."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt trên màn hình rồi đó: đầu nghiêng trên gối, mắt nhắm, miệng hé. Gương mặt ấy cho bạn cảm giác gì?", [
   ("Yên nghỉ", "Bạn thấy sự yên nghỉ sau đau đớn.", None),
   ("Mệt mỏi", "Bạn thấy sự mệt mỏi còn đọng trên gương mặt.", None),
   ("Đau đớn", "Bạn thấy dấu vết của đau đớn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn thêm khóe miệng nhé.", None),
 ], fb="Gương mặt ở xa nhất, nhưng vẫn là nơi mắt tìm đến.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Có người nói gương mặt như dõi theo người xem khi họ đi qua bức tranh. Bạn thử nghiêng đầu nhìn lại, bạn thấy thế nào?", [
   ("Đúng là như vậy", "Bạn thấy gương mặt như quay theo mình.", None),
   ("Mình không thấy", "Bạn không thấy hiệu ứng ấy trên màn hình.", None),
   ("Thấy hơi rợn", "Bạn thấy hơi rợn khi nghĩ tới điều đó.", None),
 ], fb="Phối cảnh tạo ảo giác gương mặt dõi theo người xem.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi về góc nhìn, gương mặt dõi theo", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho gương mặt ấy một từ, bạn chọn từ nào?", [
   ("Bình an", "Bạn chọn \"bình an\".", None),
   ("Kiệt sức", "Bạn chọn \"kiệt sức\".", None),
   ("Chờ đợi", "Bạn chọn \"chờ đợi\", như đang chờ một điều sắp tới.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, từ ấy có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt một từ cho gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn thân thể từ chân lên đầu: nó ngắn lại, như bị nén. Bạn thấy cách vẽ ấy thế nào?", [
   ("Rất thật", "Bạn thấy đúng như khi nhìn một người nằm từ phía chân.", None),
   ("Lạ", "Bạn thấy thân thể lạ, khó đoán kích thước.", None),
   ("Mạnh mẽ", "Bạn thấy cách vẽ ấy đẩy thân thể ra sát mình.", None),
 ], fb="Cách vẽ này gọi là phối cảnh rút ngắn.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Người xem khó đoán kích thước thật của thân thể. Có nhà nghiên cứu nói bức tranh 'cho phép gần ngay bên cạnh nhưng từ chối mọi sự thân mật'. Bạn thấy câu ấy đúng không?", [
   ("Đúng", "Bạn thấy mình rất gần mà vẫn không chạm được.", None),
   ("Không hẳn", "Bạn thấy mình vẫn gần gũi với thân thể.", None),
   ("Mình chưa hiểu lắm", "Không sao, bạn thử nghĩ: mình đứng sát mà có muốn đưa tay chạm không?", None),
 ], fb="Gần mà không chạm được là cảm giác đặc biệt của bức tranh.", d=q("Q2A.4_B"),
    **trig("Người dùng hỏi vì sao gần mà xa", "C4")),
 "Q2A.4_B": Q("Thân thể nằm chân hướng ra, một tư thế đôi khi dùng để vẽ kẻ thua trận. Mantegna lại dùng nó cho một nhân vật thiêng liêng. Bạn thấy lựa chọn ấy thế nào?", [
   ("Táo bạo", "Bạn thấy rất táo bạo.", None),
   ("Gần gũi, rất người", "Bạn thấy nó làm Chúa gần với con người hơn.", None),
   ("Hơi khó chấp nhận", "Bạn thấy hơi khó chấp nhận với một nhân vật thiêng liêng.", None),
 ], fb="Một tư thế thường ngày có thể làm một cảnh thiêng trở nên rất người.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi tư thế nằm có ý nghĩa gì", "C8")),
 "Q2A.2_C": Q("Làn da xám nhạt, gần như cùng màu với tấm khăn và phiến đá. Bạn thấy màu da ấy gợi gì?", [
   ("Sự chết", "Bạn thấy rõ đây là một người đã chết.", None),
   ("Như tượng đá", "Bạn thấy thân thể như một bức tượng.", None),
   ("Lạnh", "Bạn thấy hơi ấm đã rời khỏi thân thể.", None),
 ], fb="Màu da hòa vào màu đá làm thân thể như đã thành một phần của phiến đá.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu thân thể có làn da hồng hào như người đang ngủ, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Bớt đau buồn", "Bạn thấy bức tranh sẽ bớt bi thương.", None),
   ("Mất sự thật", "Bạn thấy sẽ mất cảm giác thật của cái chết.", None),
   ("Không khác mấy", "Bạn thấy góc nhìn vẫn đủ mạnh.", None),
 ], fb="Thử đổi một màu là cách thấy vai trò của nó.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn đôi bàn chân và bàn tay nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đôi bàn chân", "Bạn để ý đôi bàn chân to nhất tranh, ngay trước mặt.", q("Q2B.2_A")),
   ("Những vết đinh", "Bạn để ý những lỗ đinh trên tay và chân.", q("Q2B.2_A")),
   ("Bàn tay buông lỏng", "Bạn để ý bàn tay buông trên tấm khăn.", q("Q2B.2_B")),
   ("Vết thương bên sườn", "Bạn tìm vết thương ở cạnh sườn.", q("Q2B.2_C")),
 ], fb="Những vết thương được đặt ngay nơi mắt người xem chạm tới đầu tiên."),
 "Q2B.2_A": Q("Mình đã phóng to đôi bàn chân trên màn hình rồi đó: hai bàn chân ngay trước mắt, mỗi bàn có một vết đinh. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Đau", "Bạn thấy đau khi nhìn những vết đinh.", None),
   ("Thương", "Bạn thấy thương cho người đã chịu đựng.", None),
   ("Muốn quay đi", "Bạn muốn quay đi, không muốn nhìn lâu.", None),
   ("Mình không chắc", "Không chắc cũng dễ hiểu, đây là một chi tiết rất mạnh.", None),
 ], fb="Đôi bàn chân là thứ gần người xem nhất.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Theo đúng phối cảnh, đôi bàn chân phải to hơn nhiều. Mantegna đã vẽ chúng nhỏ lại. Bạn nghĩ vì sao?", [
   ("Để không che thân thể", "Bạn nghĩ để đôi chân không che hết thân thể.", None),
   ("Để cân đối hơn", "Bạn nghĩ để bức tranh cân đối hơn.", None),
   ("Ông vẽ nhầm", "Bạn nghĩ có thể ông vẽ nhầm.", None),
 ], fb="Mantegna chấp nhận 'sai' để giữ được cả hình người.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi vì sao bàn chân nhỏ", "C5")),
 "Q2B.4_A": Q("Một họa sĩ bậc thầy về phối cảnh lại cố ý phá luật phối cảnh. Bạn thấy điều đó thế nào?", [
   ("Rất thông minh", "Bạn thấy biết khi nào phá luật là dấu hiệu của bậc thầy.", None),
   ("Lạ", "Bạn thấy lạ khi một người giỏi phối cảnh lại làm vậy.", None),
   ("Mình không để ý sai", "Bạn không thấy bức tranh có gì sai, và đó chính là thành công của ông.", None),
 ], fb="Có nhà nghiên cứu cho rằng kịch tính quan trọng hơn sự chính xác ở đây.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Bạn thử nhìn bàn tay buông trên tấm khăn: các ngón hơi cong, vết đinh lộ rõ trên mu bàn tay. Bàn tay ấy cho bạn cảm giác gì?", [
   ("Buông bỏ", "Bạn thấy sự buông bỏ hoàn toàn.", None),
   ("Mềm yếu", "Bạn thấy bàn tay mềm yếu, không còn sức.", None),
   ("Vẫn như đang sống", "Bạn thấy bàn tay vẫn như của người đang sống.", None),
 ], fb="Bàn tay buông lỏng nói rõ hơn mọi lời về cái chết.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Thời Trung cổ, trên hình Chúa chịu nạn thường khắc câu: 'Hãy nhìn đây, hỡi người đi ngang, vì chính ngươi là nguyên do nỗi đau của Ta'. Bạn thấy câu ấy hợp với bức tranh không?", [
   ("Rất hợp", "Bạn thấy bức tranh như đang nói câu ấy với người xem.", None),
   ("Hơi nặng nề", "Bạn thấy câu ấy hơi nặng nề.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại những vết thương nhé.", None),
 ], fb="Đặt vết thương trước mắt người xem là một lời nhắc.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi vì sao vết thương ngay trước mắt", "C6")),
 "Q2B.2_C": Q("Vết giáo ở cạnh sườn được vẽ mờ hơn những vết đinh. Bạn có tìm thấy nó không?", [
   ("Có", "Bạn thấy vết thương nhỏ bên sườn.", None),
   ("Không", "Bạn chưa thấy, nó khá mờ dưới mép khăn.", None),
   ("Mình không muốn tìm", "Bạn không muốn nhìn kỹ vết thương, và cảm giác ấy cũng dễ hiểu.", None),
 ], fb="Bức tranh cho thấy vết đinh ở tay chân và, mờ hơn, vết giáo ở cạnh sườn.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi về các vết thương", "C2")),
 "Q2B.3_C": Q("Nếu không có vết thương nào, chỉ là một người nằm ngủ, bạn nghĩ bức tranh sẽ khác đi ra sao?", [
   ("Mất câu chuyện", "Bạn thấy sẽ không còn biết đây là ai.", None),
   ("Bớt đau", "Bạn thấy bức tranh sẽ nhẹ nhàng hơn nhiều.", None),
   ("Vẫn mạnh", "Bạn thấy góc nhìn vẫn đủ gây ấn tượng.", None),
 ], fb="Tưởng tượng bỏ một chi tiết là cách hiểu chi tiết ấy làm gì.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn ba người than khóc ở góc trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Bà cụ lau nước mắt", "Bạn để ý bà cụ áp khăn lên mắt.", q("Q2C.2_A")),
   ("Người khóc ra tiếng", "Bạn để ý người bên cạnh há miệng khóc.", q("Q2C.2_A")),
   ("Vị trí ở mép tranh", "Bạn để ý ba người bị đẩy sát mép trái.", q("Q2C.2_B")),
   ("Đôi bàn tay chắp", "Bạn để ý đôi bàn tay chắp lại.", q("Q2C.2_C")),
 ], fb="Ba người than khóc là nơi duy nhất có cảm xúc hiện rõ trên mặt."),
 "Q2C.2_A": Q("Mình đã phóng to ba người than khóc trên màn hình rồi đó: bà cụ áp khăn lau nước mắt, người bên cạnh há miệng khóc. Họ cho bạn cảm giác gì?", [
   ("Đau xót", "Bạn thấy nỗi đau xót của người thân.", None),
   ("Rất thật", "Bạn thấy họ khóc như người thật, không tô vẽ.", None),
   ("Nặng nề", "Bạn thấy nỗi buồn của họ làm tranh nặng hơn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, gương mặt họ khá nhỏ ở góc tranh.", None),
 ], fb="Nếp nhăn và miệng méo đi làm nỗi đau trở nên rất thật.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Ba người là Đức Mẹ, thánh Gioan và Maria Mađalêna. Biết vậy, bạn đoán bà cụ lau nước mắt là ai?", [
   ("Đức Mẹ", "Bạn đoán bà là Đức Mẹ, người mẹ mất con.", None),
   ("Maria Mađalêna", "Bạn đoán bà là Maria Mađalêna.", None),
   ("Mình không đoán được", "Không sao, bức tranh không ghi tên ai.", None),
 ], fb="Một người mẹ già khóc con là hình ảnh ai cũng hiểu.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi ba người là ai", "C7")),
 "Q2C.4_A": Q("Không ai trong ba người chạm vào thân thể. Bạn nghĩ vì sao?", [
   ("Vì quá đau", "Bạn nghĩ họ quá đau để chạm vào.", None),
   ("Vì kính sợ", "Bạn nghĩ họ không dám chạm vào một người thiêng liêng.", None),
   ("Vì không gian chật", "Bạn nghĩ họ bị đẩy ra rìa vì không gian quá chật.", None),
 ], fb="Có nhà nghiên cứu viết: không người than khóc nào dám chạm vào thi thể.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao không ai chạm vào", "C6")),
 "Q2C.2_B": Q("Ba người bị đẩy sát mép trái, gần như bị cắt khỏi khung tranh. Bạn thấy vị trí ấy tạo cảm giác gì?", [
   ("Như họ chỉ ghé nhìn", "Bạn thấy họ như chỉ ghé vào nhìn.", None),
   ("Chật chội", "Bạn thấy căn phòng chật chội.", None),
   ("Tách biệt", "Bạn thấy họ tách biệt khỏi thân thể.", None),
 ], fb="Vị trí của ba người từng làm người ta tranh luận.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Có ý kiến cho rằng ba người được vẽ thêm sau này, nhưng ít ai đồng ý. Nếu bỏ họ đi, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Lạnh hơn", "Bạn thấy bức tranh sẽ lạnh và trống trải hơn.", None),
   ("Tập trung hơn", "Bạn thấy mắt sẽ chỉ còn tập trung vào thân thể.", None),
   ("Mất người dẫn cảm xúc", "Bạn thấy sẽ mất người giúp mình biết nên cảm thấy gì.", None),
 ], fb="Có một phiên bản khác của bức tranh không có người than khóc.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi ba người có phải vẽ thêm", "C7")),
 "Q2C.2_C": Q("Một đôi bàn tay chắp lại ở mép tranh. Bạn thấy cử chỉ ấy gợi gì?", [
   ("Cầu nguyện", "Bạn thấy họ đang cầu nguyện.", None),
   ("Bất lực", "Bạn thấy sự bất lực trước cái chết.", None),
   ("Kìm nén", "Bạn thấy họ đang cố kìm nén.", None),
 ], fb="Một cử chỉ tay có thể nói điều mà gương mặt giấu đi.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nhớ lại một lần bạn chứng kiến người khác buồn. Bạn có muốn lại gần hay đứng yên như ba người trong tranh?", [
   ("Lại gần", "Bạn muốn lại gần, an ủi.", None),
   ("Đứng yên", "Bạn hiểu cảm giác đứng yên vì không biết làm gì.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn phiến đá và tấm khăn liệm nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chiếc bình nhỏ", "Bạn để ý chiếc bình nhỏ có nắp ở góc phải.", q("Q2D.2_A")),
   ("Tấm khăn liệm", "Bạn để ý tấm khăn với những nếp gấp sắc.", q("Q2D.2_B")),
   ("Phiến đá chĩa ra", "Bạn để ý phiến đá hồng nhạt chĩa thẳng ra phía mình.", q("Q2D.2_C")),
   ("Căn phòng chật", "Bạn để ý bóng tối và không gian chật xung quanh.", q("Q2D.2_C")),
 ], fb="Phiến đá và tấm khăn cho biết đây là lúc nào trong câu chuyện."),
 "Q2D.2_A": Q("Mình đã phóng to góc phải trên màn hình rồi đó: một chiếc bình nhỏ có nắp đặt trên mép phiến đá. Bạn nghĩ chiếc bình dùng để làm gì?", [
   ("Đựng dầu thơm", "Bạn nghĩ bình đựng dầu thơm để xức cho thân thể.", None),
   ("Đựng nước", "Bạn nghĩ bình đựng nước để rửa.", None),
   ("Chỉ là đồ vật trong phòng", "Bạn nghĩ đó chỉ là một đồ vật trong phòng.", None),
   ("Mình không nhìn thấy nó", "Không sao, chiếc bình khá tối; bạn thử nhìn góc trên bên phải nhé.", None),
 ], fb="Một đồ vật nhỏ có thể cho biết điều sắp diễn ra.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Phiến đá này được gọi là Phiến đá Xức dầu, nơi thân thể được đặt trước khi chôn cất. Biết vậy, bạn nhìn chiếc bình khác đi không?", [
   ("Có, giờ nó có ý nghĩa", "Bạn thấy chiếc bình giờ gắn với việc xức dầu.", None),
   ("Mình thấy cảnh rõ hơn", "Bạn hiểu rõ hơn đây là lúc chuẩn bị an táng.", None),
   ("Không khác lắm", "Bạn thấy chiếc bình vẫn chỉ là chi tiết phụ.", None),
 ], fb="Tấm khăn và phiến đá cho biết đây là lúc than khóc trước khi chôn cất.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi phiến đá là gì", "C2")),
 "Q2D.4_A": Q("Nếu phải đặt tên cho khoảnh khắc trong tranh, bạn chọn tên nào?", [
   ("Trước khi chôn cất", "Bạn chọn \"trước khi chôn cất\".", None),
   ("Lời từ biệt", "Bạn chọn \"lời từ biệt\".", None),
   ("Sự im lặng", "Bạn chọn \"sự im lặng\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho khoảnh khắc là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Tấm khăn liệm có những nếp gấp sắc, cứng như được tạc. Bạn thấy nó thế nào?", [
   ("Như đá", "Bạn thấy tấm khăn cứng như đá.", None),
   ("Rất thật", "Bạn thấy tấm khăn thật đến từng nếp.", None),
   ("Làm cảnh kịch tính", "Bạn thấy nếp gấp sắc làm cảnh căng thẳng hơn.", None),
 ], fb="Nếp khăn vẽ sắc nét góp phần tạo kịch tính.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về tấm khăn", "C3")),
 "Q2D.3_B": Q("Tấm khăn che một phần thân thể nhưng để lộ chân, tay, ngực. Bạn thấy sự che và lộ ấy làm gì?", [
   ("Hướng mắt tới vết thương", "Bạn thấy nó hướng mắt tới những vết thương.", None),
   ("Giữ sự tôn trọng", "Bạn thấy tấm khăn giữ sự tôn trọng với người đã mất.", None),
   ("Tạo những đường dẫn", "Bạn thấy nếp khăn như những đường dẫn mắt lên đầu.", None),
 ], fb="Tấm khăn vừa che vừa chỉ đường cho mắt.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Phiến đá chĩa thẳng ra phía người xem, căn phòng quanh nó chật và tối. Bạn thấy không gian ấy giống gì?", [
   ("Một nhà xác", "Bạn thấy nó giống một nhà xác.", None),
   ("Một ngôi mộ", "Bạn thấy nó như bên trong một ngôi mộ.", None),
   ("Một căn phòng nhỏ", "Bạn thấy đó chỉ là một căn phòng nhỏ.", None),
 ], fb="Không gian trong tranh chật, nhỏ, u tối, như một nhà xác.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi về không gian, căn phòng", "C3")),
 "Q2D.3_C": Q("Nếu thân thể nằm giữa một phong cảnh rộng ngoài trời, bạn nghĩ bức tranh sẽ khác đi ra sao?", [
   ("Bớt ngột ngạt", "Bạn thấy bức tranh sẽ bớt ngột ngạt.", None),
   ("Mất sự gần gũi", "Bạn thấy sẽ mất cảm giác đứng sát bên.", None),
   ("Nhẹ nhàng hơn", "Bạn thấy cảnh sẽ nhẹ nhàng hơn.", None),
 ], fb="Không gian chật là một phần của sức mạnh bức tranh.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy mắt mình đi theo đường nào?", [
   ("Từ chân lên đầu", "Bạn thấy mắt đi từ bàn chân lên gương mặt.", None),
   ("Từ người khóc sang thân thể", "Bạn thấy mắt đi từ góc trái sang giữa tranh.", None),
   ("Theo nếp khăn", "Bạn thấy nếp khăn dẫn mắt đi.", None),
   ("Mình không chắc", "Không sao, bạn thử bắt đầu từ đôi bàn chân nhé.", None),
 ], fb="Góc nhìn rút ngắn dẫn mắt đi dọc thân thể.", d=q("Q2E.2")),
 "Q2E.2": Q("Bức tranh không theo đúng hoàn toàn luật phối cảnh; không có chỗ đứng nào nhìn thân thể 'đúng' cả. Bạn thấy điều đó làm gì?", [
   ("Tăng kịch tính", "Bạn thấy nó làm cảnh kịch tính hơn.", None),
   ("Làm mình bối rối", "Bạn thấy hơi bối rối, khó đoán khoảng cách.", None),
   ("Mình không nhận ra", "Bạn không nhận ra điều gì sai, và đó là tài của họa sĩ.", None),
 ], fb="Có nhà nghiên cứu cho rằng góc nhìn 'không thể có' này tạo kịch tính hơn là chính xác.", d=q("Q2E.5"),
    **trig("Người dùng hỏi phối cảnh có đúng không", "C5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng thân thể được vẽ nằm ngang, nhìn từ bên cạnh như thường thấy. Bạn nghĩ cảm giác sẽ thay đổi thế nào?", [
   ("Bớt sốc", "Bạn thấy bức tranh sẽ bớt sốc.", None),
   ("Xa hơn", "Bạn thấy mình sẽ đứng xa, như người xem bình thường.", None),
   ("Dễ nhìn hơn", "Bạn thấy dễ nhìn hơn nhưng ít đọng lại hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại đôi bàn chân rồi tưởng tượng chúng ở bên cạnh nhé.", None),
 ], fb="Góc nhìn khác thường là lý do bức tranh khó quên.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Tấm khăn liệm", "Bạn thấy tấm khăn sáng nhất, phủ ngang thân thể.", q("Q2E.3_A")),
   ("Ngực và bụng", "Bạn thấy ngực và bụng sáng lên giữa nền tối.", q("Q2E.3_A")),
   ("Gương mặt", "Bạn thấy ánh sáng chạm nhẹ lên gương mặt.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng sáng tối nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng làm thân thể nổi lên khỏi bóng tối.", _light_entry=True),
 "Q2E.3_A": Q("Tấm khăn và thân thể sáng lên giữa bóng tối xung quanh. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Như được chiếu đèn", "Bạn thấy thân thể như được chiếu đèn trong căn phòng tối.", None),
   ("Nặng nề", "Bạn thấy tương phản mạnh làm cảnh nặng hơn.", None),
   ("Thiêng liêng", "Bạn thấy ánh sáng làm thân thể thiêng liêng.", None),
 ], fb="Tương phản sáng tối mạnh là một nét của bức tranh.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về ánh sáng", "C3")),
 "Q2E.3_B": Q("Bức tranh gần như chỉ có màu nâu và xám. Bạn thấy những màu ấy làm gì?", [
   ("Làm cảnh buồn", "Bạn thấy màu nâu xám làm cảnh buồn hơn.", None),
   ("Như một bức tượng", "Bạn thấy cả bức tranh như được tạc từ đá.", None),
   ("Làm mắt tập trung", "Bạn thấy ít màu giúp mắt tập trung vào hình.", None),
 ], fb="Màu nâu sẫm gần như đơn sắc làm cảnh thấm đẫm bi thương.", d=q("Q2E.4"),
    **trig("Người dùng hỏi vì sao tranh ít màu", "C3")),
 "Q2E.3_C": Q("Gương mặt ở xa nhất nhưng vẫn được chạm sáng. Bạn thấy điều đó làm gì?", [
   ("Giữ điểm đến cho mắt", "Bạn thấy mắt có một điểm đến ở cuối hành trình.", None),
   ("Làm gương mặt dịu", "Bạn thấy ánh sáng làm gương mặt dịu lại.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn từ chân lên gương mặt nhé.", None),
 ], fb="Một chút sáng ở cuối đường dẫn mắt giữ người xem ở lại.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to bàn tay bên phải trên màn hình rồi đó: bàn tay buông trên tấm khăn, vết đinh lộ rõ trên mu bàn tay. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Sự thật trần trụi", "Bạn thấy sự thật trần trụi của nỗi đau.", None),
   ("Sự dịu dàng", "Bạn thấy bàn tay buông lỏng có chút dịu dàng.", None),
   ("Một điểm nhấn", "Bạn thấy vết thương là điểm nhấn bên phải tranh.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn bên phải, trên tấm khăn nhé.", None),
 ], fb="Bàn tay và bàn chân là bốn điểm nhắc lại câu chuyện chịu nạn.", d=b("BRANCH_3A")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đôi bàn chân to và gần, gương mặt nhỏ và xa. Bạn thấy hai đầu ấy kể câu chuyện gì?",
   "Nếu gương mặt ở gần và đôi chân ở xa, bạn nghĩ bức tranh sẽ đổi cảm xúc ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Ba người khóc ra tiếng, còn thân thể thì lặng im. Bạn thấy hai điều ấy đặt cạnh nhau thế nào?",
   "Nếu ba người đứng quanh và ôm lấy thân thể, bạn nghĩ cảm giác 'không chạm tới được' còn không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Vết đinh trên chân và phiến đá chĩa ra cùng hướng về bạn. Bạn thấy bức tranh muốn bạn làm gì?",
   "Nếu phiến đá nằm ngang, đôi chân ở bên cạnh, bạn nghĩ lời nhắc ấy còn mạnh không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Ba người bị đẩy vào góc, phiến đá chiếm gần hết căn phòng. Bạn thấy không gian ấy nói gì về nỗi buồn?",
   "Nếu căn phòng rộng rãi, ba người đứng thoải mái, bạn nghĩ nỗi buồn có nhẹ hơn không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Thân thể sáng lên giữa màu nâu tối. Bạn thấy ánh sáng và góc nhìn cùng làm gì với người xem?",
   "Nếu cả bức tranh đầy màu sắc, bạn nghĩ nó còn bi thương như vậy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Mantegna phá luật phối cảnh để thu nhỏ đôi chân. Bạn thấy lựa chọn ấy giúp gì cho cảm xúc?",
   "Nếu đôi chân được vẽ đúng kích thước, bạn nghĩ mình sẽ nhìn thấy gì?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Đau buồn", "Bạn thấy nỗi đau buồn của sự mất mát.", q("Q3A.2_A")),
   ("Tĩnh lặng", "Bạn thấy sự tĩnh lặng sau đau đớn.", q("Q3A.2_B")),
   ("Choáng ngợp", "Bạn thấy choáng trước góc nhìn và những vết thương.", q("Q3A.2_C")),
   ("Thương cảm", "Bạn thấy lòng thương cảm cho người đã chịu nạn.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: đau, lặng, và một chút hy vọng.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Nỗi đau buồn hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người mẹ khóc", "Bạn thấy nó ở bà cụ lau nước mắt.", None),
   ("Ở những vết thương", "Bạn thấy nó ở vết đinh trên tay chân.", None),
   ("Ở màu nâu tối", "Bạn thấy nó ở màu sắc u tối.", None),
 ], fb="Nỗi đau được kể bằng cả người sống lẫn người đã mất.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự tĩnh lặng ấy làm bạn cảm thấy thế nào?", [
   ("Bình an", "Bạn thấy bình an, như mọi đau đớn đã qua.", None),
   ("Nặng nề", "Bạn thấy nặng nề, như không khí đặc lại.", None),
   ("Muốn im lặng theo", "Bạn thấy muốn im lặng đứng nhìn.", None),
 ], fb="Sự tĩnh lặng của cái chết có thể vừa nặng vừa yên.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự tĩnh lặng rõ hơn. Đó là chi tiết nào?", [
   ("Gương mặt nhắm mắt", "Bạn chọn gương mặt nhắm mắt.", q("Q3A.4")),
   ("Bàn tay buông lỏng", "Bạn chọn bàn tay buông lỏng.", q("Q3A.4")),
   ("Đứng dưới chân", "Bạn chọn chỗ đứng của chính mình; mình cùng nghĩ thêm về vị trí ấy nhé.", q("Q3B.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự choáng ngợp đến từ đâu, theo bạn?", [
   ("Từ góc nhìn", "Bạn thấy nó đến từ góc nhìn rút ngắn.", None),
   ("Từ khoảng cách quá gần", "Bạn thấy nó đến từ việc đứng quá gần.", None),
   ("Từ sự thật trần trụi", "Bạn thấy nó đến từ những vết thương không che giấu.", None),
 ], fb="Có nhà nghiên cứu gọi bức tranh là 'gần như rùng rợn'.", d=q("Q3A.4"),
    **trig("Người dùng hỏi vì sao tranh gây sốc", "C3")),
 "Q3A.2_D": Q("Sự thương cảm ấy hướng về ai nhiều nhất?", [
   ("Người đã mất", "Bạn thương người nằm trên phiến đá.", None),
   ("Người mẹ", "Bạn thương người mẹ đang khóc con.", None),
   ("Tất cả", "Bạn thương tất cả những người trong căn phòng.", None),
 ], fb="Bức tranh mời người xem đồng cảm, không chỉ đứng nhìn.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ đôi chân lên gương mặt, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ đau sang yên", "Bạn thấy từ vết thương đau đớn tới gương mặt yên nghỉ.", None),
   ("Từ gần sang xa", "Bạn thấy từ rất gần tới rất xa.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ chân lên đầu một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc theo thân thể là đọc bức tranh như một hành trình.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại gương mặt", "Bạn muốn nhìn lại gương mặt, mình cùng quay lại thân thể nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Đứng dưới chân", "Bạn chọn nghĩ về chỗ mình đang đứng.", b("BRANCH_3B")),
   ("Đúng hay đẹp", "Bạn chọn nghĩ về việc họa sĩ phá luật phối cảnh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh về cái chết có thể chỉ có nỗi đau, cũng có thể chứa hy vọng. Theo bạn, bức tranh này giữ lại điều gì?", [
   ("Chỉ nỗi đau", "Bạn thấy bức tranh chỉ giữ lại nỗi đau.", None),
   ("Nỗi đau và hy vọng", "Bạn thấy trong nỗi đau vẫn có sự chờ đợi một điều sắp tới.", None),
   ("Một lời nhắc", "Bạn thấy bức tranh là lời nhắc cho người xem.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Bức tranh vừa là một nghiên cứu về hình người, vừa là một bi kịch rất xúc động.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh vẽ cảnh gì", "C2")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy nỗi buồn của sự mất mát.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đạo và người không có đạo sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý góc nhìn, người để ý vết thương, người để ý người khóc.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Khi treo ngang tầm mắt, bức tranh đặt bạn đứng ngay dưới chân, trước những vết thương. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người thân", "Bạn thấy mình như một người thân vừa bước vào.", q("Q3B.2_A")),
   ("Như người đi ngang", "Bạn thấy mình như người đi ngang bị giữ lại.", q("Q3B.2_B")),
   ("Như người có lỗi", "Bạn thấy mình như người có lỗi trước nỗi đau ấy.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu là người thân vừa bước vào, bạn muốn làm gì đầu tiên?", [
   ("Đứng lặng", "Bạn muốn đứng lặng một lúc.", None),
   ("Lại an ủi người mẹ", "Bạn muốn lại an ủi người mẹ.", None),
   ("Phủ lại tấm khăn", "Bạn muốn phủ lại tấm khăn cho ngay ngắn.", None),
 ], fb="Đặt mình vào bức tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là người đi ngang bị giữ lại trước những vết thương, bạn nghĩ bức tranh muốn nói gì với mình?", [
   ("Hãy nhìn", "Bạn nghe bức tranh nói: hãy dừng lại và nhìn.", None),
   ("Hãy nhớ", "Bạn nghe bức tranh nói: hãy nhớ vì sao điều này xảy ra.", None),
   ("Mình không nghe thấy gì", "Bạn chỉ thấy một bức tranh, và cách nhìn ấy cũng có lý.", None),
 ], fb="Bức tranh gợi lại câu khắc: 'Hãy nhìn đây, hỡi người đi ngang'.", d=q("Q3B.5"),
    **trig("Người dùng hỏi bức tranh muốn nói gì với người xem", "C6")),
 "Q3B.2_C": Q("Cảm giác có lỗi ấy đến từ đâu, theo bạn?", [
   ("Từ việc đứng quá gần", "Bạn thấy đứng sát những vết thương làm mình thấy liên quan.", None),
   ("Từ câu chuyện tôn giáo", "Bạn biết câu chuyện nói Chúa chịu nạn vì con người.", None),
   ("Mình không chắc", "Không chắc cũng không sao, cảm giác có khi đến trước lời giải thích.", None),
 ], fb="Bức tranh được vẽ để người xem không đứng ngoài.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng bà cụ quay sang nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Con tôi đây", "Bạn nghe bà nói \"con tôi đây\".", None),
   ("Hãy ở lại với chúng tôi", "Bạn nghe bà nhờ bạn ở lại.", None),
   ("Mình không đoán được", "Một gương mặt đang khóc thì khó đoán lời, có lẽ bà để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bạn đứng ở phía đầu, nhìn xuống đôi chân. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Gần gương mặt hơn", "Bạn thấy mình sẽ gần gương mặt, thân mật hơn.", None),
   ("Mất lời nhắc về vết thương", "Bạn thấy vết thương ở chân sẽ xa đi.", None),
   ("Bớt choáng", "Bạn thấy bức tranh sẽ bớt choáng.", None),
 ], fb="Tưởng tượng một chỗ đứng khác giúp thấy chỗ đứng hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Mantegna giỏi phối cảnh, nhưng ông cố ý vẽ đôi chân nhỏ lại, 'sai' so với luật. Bạn thấy một bức tranh nên đúng hay nên mạnh?", [
   ("Nên mạnh", "Bạn thấy cảm xúc quan trọng hơn sự chính xác.", q("Q3C.2_A")),
   ("Nên đúng", "Bạn thấy họa sĩ nên giữ luật phối cảnh.", q("Q3C.2_B")),
   ("Cả hai", "Bạn thấy bức tranh tốt cần cả đúng lẫn mạnh.", q("Q3C.2_C")),
 ], fb="Đây là câu hỏi các nhà nghiên cứu vẫn bàn về bức tranh này.",
    **trig("Người dùng hỏi phối cảnh có đúng không", "C5")),
 "Q3C.2_A": Q("Nhớ lại một bức ảnh hay một cảnh phim gây ấn tượng mạnh với bạn. Nó có hoàn toàn 'đúng' với đời thật không?", [
   ("Không, nó được làm cho mạnh hơn", "Bạn nhận ra những hình ảnh mạnh thường được làm khác đời thật.", None),
   ("Có, nó rất thật", "Bạn thấy hình ảnh ấy mạnh vì nó rất thật.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu Mantegna vẽ đúng luật, đôi chân sẽ to và che gần hết thân thể. Bạn vẫn thích bản 'đúng' ấy hơn không?", [
   ("Vẫn thích bản đúng", "Bạn vẫn thích sự chính xác.", None),
   ("Không, giờ mình hiểu", "Bạn hiểu vì sao ông chọn 'sai'.", None),
   ("Mình muốn xem thử", "Bạn muốn xem thử cả hai để so sánh.", None),
 ], fb="So sánh bản 'đúng' và bản 'mạnh' giúp hiểu lựa chọn của họa sĩ.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có nhà nghiên cứu nói ở đây, đường phối cảnh mang ý nghĩa biểu tượng hơn là cấu trúc. Bạn thấy câu ấy thế nào?", [
   ("Hợp lý", "Bạn thấy đường phối cảnh dẫn mắt tới ý nghĩa hơn là tới chiều sâu.", None),
   ("Hơi khó hiểu", "Bạn thấy câu ấy hơi khó hiểu.", None),
   ("Mình thích nhìn hơn nghĩ", "Bạn thích cảm nhận bằng mắt hơn là giải thích.", None),
 ], fb="Phối cảnh ở đây phục vụ cảm xúc và ý nghĩa.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với câu hỏi 'đúng hay mạnh' trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về việc họa sĩ phá luật để tạo sức mạnh. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi hiểu lựa chọn của họa sĩ, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó mạnh hơn", "Bạn thấy bức tranh mạnh hơn khi biết nó được tính toán.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại đôi chân", "Bạn muốn nhìn lại đôi chân, mình cùng quay về các vết thương nhé.", b("BRANCH_2B")),
 ], fb="Hiểu lựa chọn của họa sĩ thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C9"]}),
   ("Bức tranh vẽ cảnh gì?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Vì sao gây ấn tượng mạnh?", "", q("Q3D.2_C"), {"context": ["C3", "C4"]}),
   ("Vì sao đôi chân nhỏ?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Ba người than khóc là ai?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Tư thế nằm có ý nghĩa gì?", "", q("Q3D.2_F"), {"context": ["C6", "C8"]}),
   ("Có bản khác không?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh vẫn nằm trong nhà Mantegna khi ông mất, nên người ta tranh luận nó được vẽ sớm hay muộn. Biết vậy, bạn có nhìn bức tranh khác đi không?", [
   ("Có, như một bức tranh riêng", "Bạn thấy đây có thể là bức tranh ông giữ cho riêng mình.", S4),
   ("Mình tò mò vì sao ông giữ", "Bạn tò mò vì sao ông không bán hay tặng nó.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững dù vẽ lúc nào.", S4),
 ], fb="Một bức tranh họa sĩ giữ lại đến cuối đời thường có ý nghĩa riêng."),
 "Q3D.2_B": Q("Than khóc Chúa Kitô là cảnh sau khi Chúa được đưa xuống khỏi thập giá, trước khi chôn cất. Bạn thấy Mantegna kể cảnh ấy khác thường ở đâu?", [
   ("Ở góc nhìn", "Bạn thấy khác thường nhất là góc nhìn từ dưới chân.", S4),
   ("Ở sự trần trụi", "Bạn thấy khác thường ở những vết thương không che giấu.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Một đề tài quen thuộc có thể trở nên mới hoàn toàn qua một góc nhìn."),
 "Q3D.2_C": Q("Màu nâu đơn sắc, không gian chật như nhà xác, góc nhìn ngay dưới chân. Bạn có muốn nhìn lại thân thể không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về thân thể trên phiến đá nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Đôi chân được thu nhỏ để không che thân thể; có nhà nghiên cứu cho rằng giữ đúng tỷ lệ sẽ làm mất sự đồng cảm. Bạn có muốn nhìn lại đôi chân không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về các vết thương nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một lựa chọn 'sai' có chủ ý có thể là một lựa chọn rất đúng."),
 "Q3D.2_E": Q("Đức Mẹ, thánh Gioan, Maria Mađalêna đứng tách ra một bên; có người từng nghĩ họ được vẽ thêm. Bạn nghĩ sao?", [
   ("Họ thuộc về bức tranh", "Bạn thấy họ cần thiết cho cảm xúc của cảnh.", S4),
   ("Có thể là vẽ thêm", "Bạn thấy vị trí của họ hơi lạ.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Ý kiến 'vẽ thêm' không được nhiều người chấp nhận."),
 "Q3D.2_F": Q("Tư thế chân hướng ra từng dùng cho kẻ thua trận; ở đây nó đặt người xem trước những vết thương như một lời nhắc. Bạn thấy hai ý ấy thế nào?", [
   ("Mâu thuẫn mà sâu sắc", "Bạn thấy một tư thế 'thua' lại mang ý nghĩa lớn.", None),
   ("Lời nhắc mạnh hơn", "Bạn thấy ý nghĩa lời nhắc quan trọng hơn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây đều là cách đọc của các nhà nghiên cứu.", None),
 ], fb="Một tư thế có thể mang nhiều lớp nghĩa.", d=S4),
 "Q3D.2_G": Q("Năm 1941, một phiên bản không có người than khóc được công bố ở Mỹ. Bạn thích bản nào hơn?", [
   ("Bản có người than khóc", "Bạn thích bản có người khóc, vì có cảm xúc của người sống.", S4),
   ("Bản không có", "Bạn tò mò bản chỉ có thân thể sẽ trông thế nào.", S4),
   ("Mình muốn xem cả hai", "Bạn muốn xem cả hai để so sánh.", S4),
 ], fb="So sánh hai phiên bản giúp thấy vai trò của từng chi tiết."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong căn phòng để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt người mẹ", "Bạn nhìn từ người mẹ: đứa con nằm đó, không chạm được.", None),
   ("Qua mắt thánh Gioan", "Bạn nhìn từ người môn đệ: người thầy đã ra đi.", None),
   ("Qua mắt Mantegna", "Bạn nhìn từ họa sĩ: làm sao để người xem không thể quay đi.", None),
   ("Qua mắt một người hầu dọn phòng", "Bạn nhìn từ một người ngoài: một căn phòng lặng, một chiếc bình chờ được dùng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một nỗi buồn khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác đứng dưới đôi chân ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn thân thể nằm trên phiến đá, rút ngắn từ chân lên gương mặt nhắm mắt.",
  "Bạn đã đứng trước đôi bàn chân có vết đinh, được thu nhỏ để không che thân thể.",
  "Bạn nhớ ba người than khóc ở góc trái, không ai dám chạm vào.",
  "Bạn đã để ý tấm khăn liệm, phiến đá xức dầu và chiếc bình nhỏ trong góc tối.",
  "Bạn nhớ màu nâu xám gần như đơn sắc và góc nhìn đặt mình ngay dưới chân.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
