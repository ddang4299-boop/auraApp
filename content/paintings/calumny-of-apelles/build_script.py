"""Kịch bản Socratic: Lời vu khống của Apelles (Botticelli). Chạy: python content/paintings/calumny-of-apelles/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Calumny of Apelles"
U = "Gallerie degli Uffizi: Calunnia (Inv. 1890 n. 1496)"
BRIEF = {
 "title_vi": "Lời vu khống của Apelles", "artist_vi": "Sandro Botticelli", "painting_type": "figure",
 "figure_terms": "nhà vua tai lừa, Vu Khống và đồng bọn, chàng trai vô tội, Hối Hận và Sự Thật",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Ông vua tai lừa", "short": "Nhà vua",
   "keywords": ["nhà vua", "tai lừa", "midas", "ngai vàng", "thì thầm", "ngu dốt", "nghi ngờ"]},
  {"id": "BRANCH_2B", "title": "Vu Khống và đồng bọn", "short": "Vu Khống",
   "keywords": ["vu khống", "chải tóc", "ngọn đuốc", "hận thù", "lừa lọc", "âm mưu", "áo đen trùm mũ"]},
  {"id": "BRANCH_2C", "title": "Chàng trai vô tội", "short": "Chàng trai",
   "keywords": ["chàng trai", "nạn nhân", "kéo tóc", "chắp tay", "vô tội", "nằm trên sàn"]},
  {"id": "BRANCH_2D", "title": "Hối Hận và Sự Thật", "short": "Sự Thật",
   "keywords": ["sự thật", "hối hận", "bà già áo đen", "chỉ lên trời", "trần trụi", "bên trái"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự bất công, ngột ngạt và chút hy vọng ở phía Sự Thật"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem như một nhân chứng đứng trong phòng xử"},
                 "BRANCH_3C": {"title": "Lời đồn và sự thật", "focus": "lời vu khống đi qua tai người nghe như thế nào"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W + "; " + U,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "botticelli", "uffizi", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Sandro Botticelli vẽ bức tranh bằng tempera trên gỗ, hoàn thành khoảng năm 1494–1495. Tranh nhỏ, chỉ 62 × 91 cm, nhỏ hơn nhiều so với các bức thần thoại lớn của ông. Đây có lẽ là bức tranh đề tài thế tục cuối cùng của Botticelli còn lại. Tranh nay ở Phòng trưng bày Uffizi, Florence."},
  {"code": "C2", "topic": "Apelles bị vu khống", "source": W, "certainty": "contested",
   "keywords": ["apelles", "bị vu khống", "ptolemy", "antiphilos", "minh oan", "xử tử"],
   "trigger_condition": "Hỏi Apelles là ai, câu chuyện gốc là gì",
   "content": "Apelles là danh họa Hy Lạp cổ đại. Theo nhà văn Lucian, một họa sĩ đối thủ tên Antiphilos tố cáo Apelles với vua Ai Cập Ptolemy rằng ông dính vào một âm mưu phản loạn. Nhà vua suýt xử tử Apelles thì một tù nhân xác nhận ông vô tội; kẻ vu khống bị giao cho Apelles làm nô lệ, kèm theo vàng. Apelles vẽ một bức tranh để trút nỗi uất ức ấy. Câu chuyện có chỗ khó tin: Apelles thường được coi là người cùng thời Alexander Đại đế, sống trước vụ âm mưu ấy khoảng một trăm năm."},
  {"code": "C3", "topic": "Dựng lại một bức tranh đã mất", "source": W,
   "keywords": ["lucian", "bức tranh đã mất", "ekphrasis", "alberti", "lời tả", "dựng lại"],
   "trigger_condition": "Hỏi Botticelli dựa vào đâu, tranh gốc còn không",
   "content": "Không bức tranh nào của Apelles còn lại. Lucian tả lại bức tranh trong tác phẩm 'Về sự vu khống'. Năm 1435, Leon Battista Alberti khen đề tài này trong cuốn sách về hội họa và khuyên các họa sĩ vẽ lại nó; thế kỷ 15 có bốn bản dịch văn Lucian sang tiếng Latin và tiếng Ý. Botticelli không phải người đầu tiên vẽ đề tài này, nhưng đây là bức duy nhất của ông dựng lại gần như trọn vẹn một bức tranh cổ."},
  {"code": "C4", "topic": "Ai là ai trong tranh", "source": W,
   "keywords": ["nhân vật", "ai là ai", "âm mưu", "lừa lọc", "hận thù", "đố kỵ"],
   "trigger_condition": "Hỏi các nhân vật là ai",
   "content": "Từ trái sang phải: Sự Thật trần trụi chỉ lên trời; Hối Hận áo đen; Âm Mưu áo đỏ vàng đứng trên chàng trai vô tội nằm dưới sàn; Vu Khống áo trắng xanh, cầm đuốc, kéo tóc chàng trai; Lừa Lọc phía sau chải tóc cho Vu Khống; Hận Thù (hay Đố Kỵ) là người đàn ông râu, trùm mũ áo đen, đưa tay về phía mắt nhà vua. Trên ngai là nhà vua, hai bên là Ngu Dốt và Nghi Ngờ."},
  {"code": "C5", "topic": "Nhà vua tai lừa", "source": W,
   "keywords": ["tai lừa", "vua midas", "chìa tay", "nhìn xuống", "không thấy"],
   "trigger_condition": "Hỏi vì sao nhà vua có tai lừa",
   "content": "Nhà vua có đôi tai lừa của vua Midas trong thần thoại, đúng như Lucian tả: 'Midas với đôi tai rất to'. Ngu Dốt và Nghi Ngờ nắm tai ông mà nói vào. Ông chìa tay về phía Vu Khống, nhưng mắt lại nhìn xuống, nên không thấy được cảnh đang diễn ra."},
  {"code": "C6", "topic": "Chàng trai vô tội", "source": W,
   "keywords": ["nạn nhân", "chắp tay cầu nguyện", "bắt chéo chân", "đóng đinh", "gọi thần linh"],
   "trigger_condition": "Hỏi chàng trai nằm dưới sàn là ai",
   "content": "Theo Lucian, Vu Khống kéo tóc một chàng trai đang giơ tay lên trời, gọi thần linh làm chứng cho sự vô tội của mình. Botticelli vẽ chàng gần như trần truồng, hai mắt cá chân bắt chéo như người sắp bị đóng đinh, hai tay chắp lại cầu nguyện."},
  {"code": "C7", "topic": "Tượng, phù điêu và những chỗ mượn", "source": W,
   "keywords": ["tượng", "phù điêu", "sự ra đời của thần vệ nữ", "nhân mã", "zeuxis", "castagno"],
   "trigger_condition": "Hỏi về tượng và phù điêu trong đại sảnh",
   "content": "Lucian không tả bối cảnh, nên Botticelli tự tưởng tượng một đại sảnh đầy tượng và phù điêu: anh hùng cổ đại, sinh vật thần thoại, cảnh chiến trận. Nhiều phù điêu trích lại tranh cũ của chính ông. Hình Sự Thật rõ ràng mượn từ thần Vệ Nữ trong 'Sự ra đời của thần Vệ Nữ'. Pho tượng giống Thánh George trong hốc tường giữa có lẽ lấy từ một bức bích họa của Andrea del Castagno. Dưới ngai là cảnh một gia đình nhân mã, dựng lại một bức tranh đã mất khác của họa sĩ Hy Lạp Zeuxis mà Lucian cũng từng tả."},
  {"code": "C8", "topic": "Không gian ngột ngạt", "source": W,
   "keywords": ["không gian", "phối cảnh", "điểm tụ", "ngột ngạt", "gầy dài", "biển"],
   "trigger_condition": "Hỏi về bố cục, phối cảnh, vì sao thấy ngột ngạt",
   "content": "Nhà sử học Frederick Hartt cho rằng cảm giác ngột ngạt của bức tranh một phần đến từ không gian phi lý: phần lớn kiến trúc dồn về một điểm tụ quanh đầu Lừa Lọc, nhưng gờ đá và vòm ở giữa lại dùng một điểm tụ thấp hơn nhiều. Đám người di chuyển ngang tranh, trong khi phối cảnh kéo mắt vào sâu. Các nhân vật sống đều gầy, dài, khác hẳn những pho tượng; biển ngoài cửa vòm phẳng, trơn."},
  {"code": "C9", "topic": "Vẽ cho ai", "source": W,
   "keywords": ["vẽ cho ai", "tặng", "vasari", "segni", "medici", "pitti"],
   "trigger_condition": "Hỏi Botticelli vẽ cho ai, bức tranh đi đâu",
   "content": "Bức tranh không lớn, có lẽ Botticelli vẽ cho chính mình, như bức 'Giáng sinh huyền bí'. Vài chục năm sau, Giorgio Vasari thấy nó trong bộ sưu tập của con trai Antonio Segna Guidi, một chủ ngân hàng Florence, và nói rằng đó là quà Botticelli tặng. Về sau tranh vào bộ sưu tập nhà Medici ở cung điện Pitti, và đến năm 1773 thì ở Uffizi."},
  {"code": "C10", "topic": "Có ám chỉ ai không?", "source": W, "certainty": "contested",
   "keywords": ["ám chỉ", "savonarola", "dòng đa minh", "bị tố cáo", "chính ông"],
   "trigger_condition": "Hỏi bức tranh có ám chỉ ai không",
   "content": "Nhiều người đoán Botticelli nghĩ tới một người bị vu khống cụ thể, có thể là chính ông, hoặc tu sĩ Savonarola. Áo đen phủ ngoài áo trắng của Hối Hận giống áo dòng Đa Minh của Savonarola. Năm 1502, một lá thư nặc danh tố cáo Botticelli với chính quyền. Không có bằng chứng chắc chắn cho cách đọc nào."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao nhà vua có tai lừa?",
                     "Các nhân vật là ai?", "Apelles là ai?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: đại sảnh đá trắng, ông vua trên ngai bên phải, đám người kéo một chàng trai trên sàn, hai người phụ nữ đứng bên trái. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Căng thẳng", "Bạn cảm được sự căng thẳng như trước một bản án.", q("Q1.1_A")),
   ("Bất công", "Bạn thấy có điều gì đó bất công.", q("Q1.1_B")),
   ("Hỗn loạn", "Bạn thấy đám người xô đẩy, hỗn loạn.", q("Q1.1_C")),
   ("Lạnh lẽo", "Bạn thấy đại sảnh đá trắng lạnh lẽo.", q("Q1.1_D")),
   ("Như một vở kịch", "Bạn thấy như đang xem một vở kịch trên sân khấu.", q("Q1.1_E")),
   ("Thương cảm", "Bạn thấy thương cho ai đó trong tranh.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự căng thẳng ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ngọn đuốc", "Bạn thấy nó ở ngọn đuốc đang cháy.", b("BRANCH_2B")),
   ("Hai người thì thầm", "Bạn thấy nó ở hai người ghé tai nhà vua.", b("BRANCH_2A")),
   ("Bàn tay chắp lại", "Bạn thấy nó ở bàn tay chắp lại của chàng trai.", b("BRANCH_2C")),
   ("Những đường thẳng của kiến trúc", "Bạn thấy nó ở những cột, vòm thẳng tắp bao quanh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự căng thẳng ấy được dựng lên từ đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Điều bất công ấy hiện ra ở đâu, theo bạn?", [
   ("Người bị kéo tóc", "Bạn thấy nó ở người bị kéo tóc lê trên sàn.", b("BRANCH_2C")),
   ("Nhà vua không nhìn", "Bạn thấy nó ở nhà vua không thèm nhìn.", b("BRANCH_2A")),
   ("Đám đông vây quanh", "Bạn thấy nó ở đám đông vây lấy một người.", b("BRANCH_2B")),
   ("Người đứng ngoài lề", "Bạn thấy nó ở người đứng ngoài lề bên trái, không ai để ý.", b("BRANCH_2D")),
 ], fb="Mình cùng nhìn gần từng phía của sự bất công ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự hỗn loạn ấy đến từ đâu, theo bạn?", [
   ("Vạt áo bay", "Bạn thấy nó ở những vạt áo tung bay.", b("BRANCH_2B")),
   ("Cánh tay vươn ra", "Bạn thấy nó ở những cánh tay vươn về phía nhà vua.", b("BRANCH_2A")),
   ("Người nằm sõng soài", "Bạn thấy nó ở người nằm sõng soài dưới sàn.", b("BRANCH_2C")),
   ("Đại sảnh ngay ngắn", "Bạn thấy nó nổi lên giữa đại sảnh ngay ngắn.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng gỡ từng lớp của đám đông ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cái lạnh ấy nằm ở đâu rõ nhất với bạn?", [
   ("Đá trắng và tượng", "Bạn thấy nó ở đá trắng và những pho tượng.", b("BRANCH_2E"), CL),
   ("Bà già áo đen", "Bạn thấy nó ở bà già áo đen trùm kín.", b("BRANCH_2D")),
   ("Biển phẳng lặng", "Bạn thấy nó ở mặt biển phẳng lặng ngoài vòm.", b("BRANCH_2E"), CL),
   ("Gương mặt nhà vua", "Bạn thấy nó ở gương mặt nhà vua.", b("BRANCH_2A")),
 ], fb="Mình cùng xem cái lạnh ấy được làm nên từ gì nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác sân khấu ấy đến từ đâu, theo bạn?", [
   ("Đại sảnh như phông cảnh", "Bạn thấy đại sảnh như một phông cảnh.", b("BRANCH_2E"), CL),
   ("Diễn viên xếp hàng ngang", "Bạn thấy các nhân vật xếp hàng ngang như diễn viên.", b("BRANCH_2B")),
   ("Điệu bộ của nhà vua", "Bạn thấy nó ở điệu bộ của nhà vua.", b("BRANCH_2A")),
   ("Ngón tay chỉ lên trời", "Bạn thấy nó ở ngón tay chỉ lên trời.", b("BRANCH_2D")),
 ], fb="Mình cùng xem vở kịch ấy diễn ra thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Bạn thấy thương cho ai nhất?", [
   ("Chàng trai trên sàn", "Bạn thương chàng trai trên sàn.", b("BRANCH_2C")),
   ("Người phụ nữ trần trụi", "Bạn thương người phụ nữ đứng một mình bên trái.", b("BRANCH_2D")),
   ("Nhà vua bị lừa", "Bạn thương cả nhà vua đang bị lừa.", b("BRANCH_2A")),
   ("Người bị chải tóc", "Bạn thương người phụ nữ bị đám người vây quanh chải tóc.", b("BRANCH_2B")),
 ], fb="Mình cùng nhìn gần người mà bạn thương nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Nhà vua", "Bạn chọn ông vua trên ngai, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Vu Khống", "Bạn chọn nhóm người ở giữa, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Chàng trai", "Bạn chọn chàng trai trên sàn, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Sự Thật", "Bạn chọn hai người phụ nữ bên trái, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Đại sảnh và bố cục", "Bạn chọn lùi lại, mình cùng nhìn cả đại sảnh và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn ông vua trên ngai bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đôi tai dài", "Bạn để ý đôi tai dài khác thường của ông.", q("Q2A.2_A")),
   ("Hai người ghé tai", "Bạn để ý hai người phụ nữ ghé sát nói vào tai ông.", q("Q2A.2_A")),
   ("Bàn tay chìa ra", "Bạn để ý bàn tay ông chìa ra phía trước.", q("Q2A.2_B")),
   ("Ngai cao", "Bạn để ý chiếc ngai cao trên mấy bậc đá.", q("Q2A.2_C")),
 ], fb="Nhà vua là người sẽ phán xử, nhưng ông nghe bằng tai ai?"),
 "Q2A.2_A": Q("Mình đã phóng to nhà vua rồi đó: nhà vua râu đen áo đỏ ngồi trên ngai, tay vươn ra; hai người phụ nữ ghé sát, nắm lấy tai ông thì thầm. Bạn thấy ông đang nghe thế nào?", [
   ("Nghe say sưa", "Bạn thấy ông nghe say sưa.", None),
   ("Bị giữ chặt", "Bạn thấy ông như bị giữ chặt, không thoát ra được.", None),
   ("Lơ đãng", "Bạn thấy ông lơ đãng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hai bàn tay đang nắm tai ông nhé.", None),
 ], fb="Đôi tai ấy là tai lừa của vua Midas trong thần thoại.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao nhà vua có tai lừa", "C5")),
 "Q2A.3_A": Q("Hai người thì thầm bên tai vua tên là Ngu Dốt và Nghi Ngờ. Bạn thấy hai cái tên ấy hợp với họ không?", [
   ("Rất hợp", "Bạn thấy rất hợp.", None),
   ("Bất ngờ", "Bạn thấy bất ngờ, họ trông xinh đẹp mà.", None),
   ("Đáng sợ", "Bạn thấy đáng sợ khi kẻ cai trị nghe theo họ.", None),
 ], fb="Người xem thời ấy biết rõ từng nhân vật qua lời tả của Lucian.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi các nhân vật là ai", "C4")),
 "Q2A.4_A": Q("Nếu bạn được nói một câu vào tai nhà vua, bạn sẽ nói gì?", [
   ("Hãy nhìn tận mắt", "Bạn sẽ bảo ông hãy tự nhìn tận mắt.", None),
   ("Hãy nghe người bị tố", "Bạn sẽ bảo ông hãy nghe chàng trai nói.", None),
   ("Đừng vội", "Bạn sẽ bảo ông đừng vội phán xử.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đứng vào chỗ người thì thầm là cách hiểu sức mạnh của lời nói.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Nhà vua chìa tay về phía người phụ nữ áo trắng xanh, nhưng mắt ông lại nhìn xuống. Bạn thấy điều đó nói gì?", [
   ("Ông không thấy gì", "Bạn thấy ông không thấy được cảnh đang diễn ra.", None),
   ("Ông đã quyết rồi", "Bạn thấy ông đã quyết từ trước.", None),
   ("Ông né tránh", "Bạn thấy ông né tránh sự thật.", None),
 ], fb="Ông chìa tay đón Vu Khống mà không nhìn.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi nhà vua đang làm gì", "C5")),
 "Q2A.3_B": Q("Người đàn ông râu đen áo đen đưa tay về phía mắt nhà vua, như muốn che đi tầm nhìn. Bạn thấy cử chỉ ấy thế nào?", [
   ("Xảo quyệt", "Bạn thấy rất xảo quyệt.", None),
   ("Như che mắt", "Bạn thấy đúng là một cái che mắt.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bàn tay vươn ra ngay trước mặt nhà vua nhé.", None),
 ], fb="Người ấy là Hận Thù, kẻ dẫn đường cho Vu Khống.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Ngai của nhà vua đặt cao trên mấy bậc đá, xa hẳn đám đông. Bạn thấy vị trí ấy thế nào?", [
   ("Quyền lực", "Bạn thấy rất quyền lực.", None),
   ("Xa cách", "Bạn thấy xa cách với mọi người.", None),
   ("Cô độc", "Bạn thấy ông cô độc trên đó.", None),
 ], fb="Người ngồi cao nhất lại là người thấy ít nhất.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Dưới chân ngai có những phù điêu vàng chạm hình người và thú. Bạn thấy chúng làm gì cho chiếc ngai?", [
   ("Làm nó lộng lẫy", "Bạn thấy chúng làm ngai lộng lẫy.", None),
   ("Kể thêm chuyện", "Bạn thấy chúng kể thêm một câu chuyện riêng.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn mặt bệ dưới chân ngai nhé.", None),
 ], fb="Một phù điêu dưới ngai dựng lại một bức tranh đã mất khác.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về phù điêu dưới ngai", "C7")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn nhóm người ở giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người áo trắng xanh", "Bạn để ý người phụ nữ áo trắng xanh ở giữa.", q("Q2B.2_A")),
   ("Hai người chải tóc", "Bạn để ý hai người đang chải tóc cho cô.", q("Q2B.2_A")),
   ("Ngọn đuốc", "Bạn để ý ngọn đuốc đang cháy.", q("Q2B.2_B")),
   ("Người áo đen trùm mũ", "Bạn để ý người đàn ông râu đen trùm mũ.", q("Q2B.2_C")),
 ], fb="Nhóm người ở giữa là những kẻ đang dẫn lời vu khống đến tai nhà vua."),
 "Q2B.2_A": Q("Mình đã phóng to nhóm người ở giữa rồi đó: người phụ nữ áo trắng xanh được hai người hầu, một áo đỏ vàng, một tóc vàng, cài hoa chải tóc; bên phải là người đàn ông râu đen trùm mũ. Bạn thấy cảnh chải tóc ấy thế nào?", [
   ("Như chuẩn bị ra mắt", "Bạn thấy như cô được chuẩn bị để ra mắt nhà vua.", None),
   ("Lạ lùng", "Bạn thấy lạ: giữa lúc kéo người lại chải tóc.", None),
   ("Đẹp mà đáng sợ", "Bạn thấy đẹp nhưng đáng sợ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn những bàn tay trên mái tóc cô nhé.", None),
 ], fb="Người áo trắng xanh là Vu Khống; hai người chải tóc là Âm Mưu và Lừa Lọc.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi các nhân vật là ai", "C4")),
 "Q2B.3_A": Q("Lời vu khống được chải chuốt cho đẹp trước khi đến tai nhà vua. Bạn thấy hình ảnh ấy nói gì về lời nói dối?", [
   ("Nói dối thường đẹp", "Bạn thấy lời nói dối thường được tô vẽ cho đẹp.", None),
   ("Cần người giúp", "Bạn thấy lời nói dối cần nhiều người tiếp tay.", None),
   ("Dễ tin hơn", "Bạn thấy lời đẹp thì dễ tin hơn.", None),
 ], fb="Lucian tả Vu Khống là một người phụ nữ đẹp tuyệt trần, nhưng đầy giận dữ.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu Vu Khống có thể nói một câu với nhà vua, bạn nghĩ cô sẽ nói gì?", [
   ("Hắn có tội", "Bạn nghe cô khẳng định chàng trai có tội.", None),
   ("Ngài phải tin tôi", "Bạn nghe cô đòi nhà vua tin mình.", None),
   ("Mọi người đều nói vậy", "Bạn nghe cô viện cớ mọi người đều nói thế.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, gương mặt cô có lẽ đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Một ngọn đuốc đang cháy giơ lên giữa đám người. Bạn nghĩ ngọn đuốc ấy là gì?", [
   ("Ngọn lửa giận", "Bạn nghĩ đó là ngọn lửa giận dữ.", None),
   ("Lời đồn lan nhanh", "Bạn nghĩ đó là lời đồn lan nhanh như lửa.", None),
   ("Ánh sáng giả", "Bạn nghĩ đó là thứ ánh sáng giả.", None),
 ], fb="Theo Lucian, Vu Khống cầm một ngọn đuốc cháy rực trong tay.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi về ngọn đuốc", "C4")),
 "Q2B.3_B": Q("Ngọn đuốc cháy giữa ban ngày, trong một đại sảnh đầy ánh sáng. Bạn thấy điều đó kỳ lạ không?", [
   ("Kỳ lạ", "Bạn thấy kỳ lạ, ban ngày cần gì đuốc.", None),
   ("Hợp lý", "Bạn thấy hợp lý vì nó là biểu tượng.", None),
   ("Như đe dọa", "Bạn thấy nó như một lời đe dọa đốt cháy.", None),
 ], fb="Ngọn đuốc không để soi đường mà để gợi cơn giận.", d=b("BRANCH_3A")),
 "Q2B.2_C": Q("Người đàn ông râu đen trùm mũ, áo đen rách, dẫn đầu nhóm người. Bạn thấy gương mặt ông thế nào?", [
   ("Dữ tợn", "Bạn thấy dữ tợn.", None),
   ("Gian xảo", "Bạn thấy gian xảo.", None),
   ("Mệt mỏi", "Bạn thấy mệt mỏi, như ốm lâu ngày.", None),
 ], fb="Lucian tả người dẫn đường xanh xao, mắt sắc, như người ốm lâu ngày: đó là Đố Kỵ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Đố Kỵ, hay Hận Thù, là kẻ dẫn Vu Khống đến trước nhà vua. Bạn thấy vì sao họa sĩ đặt ông ở hàng đầu?", [
   ("Vì đố kỵ sinh vu khống", "Bạn thấy đố kỵ là thứ sinh ra lời vu khống.", None),
   ("Vì ông gần vua nhất", "Bạn thấy ông là người gần vua nhất.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nghĩ lời vu khống bắt đầu từ đâu nhé.", None),
 ], fb="Apelles bị vu khống bởi chính một họa sĩ đối thủ đố kỵ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi Apelles bị ai vu khống", "C2")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn chàng trai trên sàn nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Bị kéo tóc", "Bạn để ý mái tóc chàng bị nắm kéo lên.", q("Q2C.2_A")),
   ("Nằm sõng soài", "Bạn để ý chàng nằm sõng soài trên sàn đỏ.", q("Q2C.2_A")),
   ("Hai tay chắp lại", "Bạn để ý hai bàn tay chắp lại trước ngực.", q("Q2C.2_B")),
   ("Gần như trần truồng", "Bạn để ý chàng gần như không mặc gì.", q("Q2C.2_C")),
 ], fb="Chàng trai là người duy nhất trong tranh bị tố cáo."),
 "Q2C.2_A": Q("Mình đã phóng to chàng trai rồi đó: chàng chỉ quấn khăn tím nằm trên sàn đỏ, tóc bị nắm kéo lên, hai bàn tay chắp lại trước ngực. Bạn cảm thấy gì khi nhìn chàng?", [
   ("Thương xót", "Bạn thấy thương xót.", None),
   ("Bất lực", "Bạn thấy sự bất lực.", None),
   ("Phẫn nộ", "Bạn thấy phẫn nộ thay chàng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt chàng nhé.", None),
 ], fb="Chàng là người vô tội đang bị lôi đến trước nhà vua.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi chàng trai là ai", "C6")),
 "Q2C.3_A": Q("Chàng bị kéo về phía nhà vua, nhưng không ai trong đám người nhìn chàng. Bạn thấy điều đó thế nào?", [
   ("Lạnh lùng", "Bạn thấy họ thật lạnh lùng.", None),
   ("Như đồ vật", "Bạn thấy chàng bị đối xử như đồ vật.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn xem mỗi người đang nhìn đâu nhé.", None),
 ], fb="Mọi ánh mắt đều hướng về nhà vua, không ai nhìn người bị tố.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu chàng trai được nói một câu để tự bào chữa, bạn nghĩ chàng sẽ nói gì?", [
   ("Tôi vô tội", "Bạn nghe chàng kêu mình vô tội.", None),
   ("Hãy hỏi người khác", "Bạn nghe chàng xin nhà vua hỏi người khác.", None),
   ("Trời biết cho tôi", "Bạn nghe chàng gọi trời làm chứng.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, đôi tay chắp lại có lẽ đã nói đủ.", None),
 ], fb="Theo Lucian, chàng gọi thần linh làm chứng cho sự vô tội của mình.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Hai bàn tay chàng chắp lại, như đang cầu nguyện. Bạn nghĩ chàng cầu xin ai?", [
   ("Nhà vua", "Bạn nghĩ chàng cầu xin nhà vua.", None),
   ("Trời cao", "Bạn nghĩ chàng cầu xin trời cao.", None),
   ("Không ai cả", "Bạn nghĩ chàng chẳng biết cầu xin ai nữa.", None),
 ], fb="Nhà vua không nghe; chỉ còn trời cao để cầu xin.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Hai mắt cá chân chàng bắt chéo nhau. Có người thấy tư thế ấy giống người sắp bị đóng đinh. Bạn thấy sao?", [
   ("Đúng vậy", "Bạn cũng thấy giống.", None),
   ("Chỉ là tình cờ", "Bạn nghĩ đó chỉ là tình cờ.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn đôi bàn chân chàng ở mép trái nhóm người nhé.", None),
 ], fb="Tư thế ấy gợi tới người vô tội chịu hình phạt.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về tư thế của chàng trai", "C6")),
 "Q2C.2_C": Q("Chàng gần như trần truồng, trong khi mọi người quanh đều mặc áo đẹp. Bạn thấy sự khác biệt ấy nói gì?", [
   ("Chàng bị tước hết", "Bạn thấy chàng đã bị tước đi mọi thứ.", None),
   ("Chàng không che giấu gì", "Bạn thấy chàng không có gì phải che giấu.", None),
   ("Chàng yếu thế", "Bạn thấy chàng yếu thế nhất.", None),
 ], fb="Áo quần trong tranh nói rõ ai có quyền, ai không.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Có một người khác trong tranh cũng không mặc gì. Bạn có tìm thấy không?", [
   ("Người phụ nữ bên trái", "Bạn tìm thấy người phụ nữ đứng ở mép trái.", None),
   ("Không thấy", "Không thấy cũng không sao, bạn thử nhìn về phía bên trái tranh nhé.", None),
   ("Có lẽ có liên quan", "Bạn đoán hai người có liên quan với nhau.", None),
 ], fb="Người vô tội và Sự Thật đều trần trụi, không có gì để che giấu.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn hai người phụ nữ bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ngón tay chỉ trời", "Bạn để ý người phụ nữ trần trụi chỉ tay lên trời.", q("Q2D.2_A")),
   ("Mái tóc vàng", "Bạn để ý mái tóc vàng dài buông xõa.", q("Q2D.2_A")),
   ("Bà già áo đen", "Bạn để ý bà già trùm áo đen.", q("Q2D.2_B")),
   ("Khoảng trống", "Bạn để ý khoảng trống giữa họ và đám đông.", q("Q2D.2_C")),
 ], fb="Hai người bên trái đứng tách hẳn khỏi đám đông."),
 "Q2D.2_A": Q("Mình đã phóng to người phụ nữ ở mép trái rồi đó: Sự Thật tóc vàng dài buông xõa ngẩng mặt, tay phải chỉ thẳng lên trời; sau lưng là những hốc tường có tượng. Bạn thấy cô thế nào?", [
   ("Bình thản", "Bạn thấy cô bình thản.", None),
   ("Cô đơn", "Bạn thấy cô đơn.", None),
   ("Tin tưởng", "Bạn thấy cô tin tưởng vào điều gì đó.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hướng ánh mắt cô nhé.", None),
 ], fb="Đó là Sự Thật, đang chỉ lên trời như gọi một công lý cao hơn.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Sự Thật có dáng đứng rất giống thần Vệ Nữ trong một bức tranh nổi tiếng khác của Botticelli. Bạn có nhận ra không?", [
   ("Có, rất giống", "Bạn nhận ra ngay.", None),
   ("Không nhận ra", "Không sao, bạn có thể so khi xem bức thần Vệ Nữ trong Kho tranh.", None),
   ("Thú vị", "Bạn thấy thú vị khi họa sĩ dùng lại một dáng người.", None),
 ], fb="Hình Sự Thật mượn từ thần Vệ Nữ trong 'Sự ra đời của thần Vệ Nữ'.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi người phụ nữ trần trụi là ai", "C7")),
 "Q2D.4_A": Q("Nếu Sự Thật có thể nói một câu với cả phòng xử, bạn nghĩ cô sẽ nói gì?", [
   ("Hãy nhìn lên", "Bạn nghe cô bảo mọi người hãy nhìn lên.", None),
   ("Tôi ở đây", "Bạn nghe cô nhắc rằng mình vẫn ở đây.", None),
   ("Rồi sẽ rõ", "Bạn nghe cô nói rồi mọi chuyện sẽ rõ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ngón tay cô có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Bà già trùm áo đen rách ngoảnh lại nhìn Sự Thật. Bạn đoán bà là ai?", [
   ("Người hối hận", "Bạn đoán bà là người đang hối hận.", None),
   ("Người đưa tang", "Bạn đoán bà là người đang để tang.", None),
   ("Một nhân chứng", "Bạn đoán bà là một nhân chứng.", None),
 ], fb="Bà là Hối Hận, đi sau đoàn người và ngoảnh lại nhìn Sự Thật đầy xấu hổ.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi bà già áo đen là ai", "C4")),
 "Q2D.3_B": Q("Hối Hận đến sau cùng, khi mọi chuyện đã rồi. Bạn thấy thứ tự ấy có đúng với đời thật không?", [
   ("Rất đúng", "Bạn thấy rất đúng: hối hận luôn đến muộn.", None),
   ("Không hẳn", "Bạn thấy không hẳn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, thứ tự các nhân vật là một câu chuyện.", None),
 ], fb="Đi từ phải sang trái là đi từ lời vu khống đến hối hận rồi sự thật.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Giữa hai người bên trái và đám đông có một khoảng trống. Bạn thấy khoảng trống ấy làm gì?", [
   ("Tách sự thật ra", "Bạn thấy nó tách sự thật khỏi đám đông.", None),
   ("Cho thấy họ đến muộn", "Bạn thấy họ như đến muộn.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn khoảng sàn đỏ giữa hai nhóm nhé.", None),
 ], fb="Sự Thật đứng xa, chậm rãi đến, như Lucian tả.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Không ai trong đám đông quay lại nhìn Sự Thật, trừ bà già áo đen. Bạn thấy điều đó thế nào?", [
   ("Đáng buồn", "Bạn thấy đáng buồn.", None),
   ("Rất thật", "Bạn thấy rất giống đời thật.", None),
   ("Còn hy vọng", "Bạn thấy vẫn còn hy vọng vì có người nhìn lại.", None),
 ], fb="Chỉ có Hối Hận nhìn thấy Sự Thật.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy đám người đang di chuyển theo hướng nào?", [
   ("Từ trái sang phải", "Bạn thấy đám người tiến từ trái sang phải, về phía nhà vua.", None),
   ("Vào sâu trong tranh", "Bạn thấy họ như đi vào sâu trong tranh.", None),
   ("Đứng yên", "Bạn thấy họ đứng yên.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn những bàn chân và vạt áo nhé.", None),
 ], fb="Đám người kéo ngang tranh về phía ngai vàng.", d=q("Q2E.2")),
 "Q2E.2": Q("Những cột và vòm thẳng tắp kéo mắt vào sâu, trong khi đám người lại đi ngang. Bạn thấy hai hướng ấy tạo cảm giác gì?", [
   ("Ngột ngạt", "Bạn thấy ngột ngạt.", None),
   ("Giằng co", "Bạn thấy như bị giằng co.", None),
   ("Bình thường", "Bạn không thấy gì lạ.", None),
 ], fb="Có nhà sử học cho rằng không gian phi lý làm bức tranh ngột ngạt.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về bố cục, phối cảnh", "C8")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng bỏ hết tượng và phù điêu, chỉ còn tường trơn. Bạn thấy bức tranh khác đi thế nào?", [
   ("Trống trải", "Bạn thấy trống trải.", None),
   ("Dễ nhìn người hơn", "Bạn thấy dễ nhìn các nhân vật hơn.", None),
   ("Mất vẻ cung điện", "Bạn thấy mất vẻ một cung điện.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả đại sảnh nhé.", None),
 ], fb="Lucian không tả bối cảnh, nên Botticelli tự dựng cả đại sảnh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về tượng và phù điêu", "C7")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời qua vòm", "Bạn thấy bầu trời qua các vòm sáng nhất.", q("Q2E.3_A")),
   ("Thân người trắng", "Bạn thấy thân người trắng của Sự Thật và chàng trai sáng nhất.", q("Q2E.3_C")),
   ("Đá trắng", "Bạn thấy đá trắng của đại sảnh sáng nhất.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng đều khắp đại sảnh, như ban ngày.", _light_entry=True),
 "Q2E.3_A": Q("Bầu trời và biển ngoài vòm phẳng lặng, trái hẳn với đám người xô đẩy bên trong. Bạn thấy điều đó tạo cảm giác gì?", [
   ("Thờ ơ", "Bạn thấy thế giới bên ngoài thờ ơ.", None),
   ("Bình yên xa xôi", "Bạn thấy bình yên nhưng xa xôi.", None),
   ("Như lối thoát", "Bạn thấy như một lối thoát.", None),
 ], fb="Biển ngoài vòm phẳng, trơn, không chút chi tiết.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Đỏ, xanh, vàng, đen nổi trên nền đá trắng. Bạn thấy màu áo giúp mình nhận ra các nhân vật thế nào?", [
   ("Dễ phân biệt", "Bạn thấy dễ phân biệt từng người.", None),
   ("Đen nổi bật", "Bạn thấy màu đen của hai người nổi bật.", None),
   ("Hơi rối", "Bạn thấy hơi rối mắt.", None),
 ], fb="Màu áo giúp người xem nhận ra từng nhân vật trong lời tả của Lucian.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Hai thân người trắng là Sự Thật và chàng trai vô tội. Bạn thấy ánh sáng nối họ với nhau thế nào?", [
   ("Như cùng một phe", "Bạn thấy họ như cùng một phe.", None),
   ("Như cùng chịu đựng", "Bạn thấy họ cùng chịu đựng.", None),
   ("Mình chưa để ý", "Không sao, bạn thử tìm hai mảng da sáng trong tranh nhé.", None),
 ], fb="Hai thân người sáng nhất là hai người không có gì để che giấu.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to hốc tường ở giữa rồi đó: trong hốc tường ngay trên nhóm người ở giữa là một pho tượng chiến binh mặc giáp, tay cầm kiếm. Bạn nghĩ pho tượng ấy thêm gì cho cảnh?", [
   ("Một người canh gác", "Bạn thấy như một người canh gác im lặng.", None),
   ("Lòng dũng cảm vắng mặt", "Bạn thấy lòng dũng cảm chỉ còn là tượng đá.", None),
   ("Chỉ để trang trí", "Bạn thấy nó chỉ để trang trí.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn hốc tường ngay trên đầu nhóm người ở giữa nhé.", None),
 ], fb="Pho tượng giống Thánh George có lẽ mượn từ một bức bích họa của Andrea del Castagno.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về pho tượng chiến binh", "C7")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Nhà vua chìa tay đón Vu Khống mà mắt nhìn xuống. Bạn thấy hai bên gặp nhau thế nào?",
   "Nếu nhà vua ngẩng lên nhìn thẳng vào đám người, bạn nghĩ cảnh sẽ đổi ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Vu Khống được chải tóc đẹp đẽ, còn chàng trai bị kéo tóc lê trên sàn. Bạn thấy hai mái tóc ấy đặt cạnh nhau thế nào?",
   "Nếu chàng trai cũng được mặc áo đẹp, bạn có còn thấy chàng yếu thế không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Chàng trai và Sự Thật đều trần trụi, ở hai đầu một khoảng sàn đỏ. Bạn thấy họ nối với nhau thế nào?",
   "Nếu Sự Thật đứng ngay cạnh chàng trai, bạn nghĩ câu chuyện có khác đi không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Nhà vua ngồi ở mép phải, Sự Thật đứng ở mép trái, xa nhau nhất. Bạn thấy khoảng cách ấy nói gì?",
   "Nếu đổi chỗ nhà vua và Sự Thật, bạn nghĩ bức tranh sẽ kể chuyện gì?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Đám người xô đẩy giữa những cột đá đứng yên. Bạn thấy kiến trúc làm đám người trông thế nào?",
   "Nếu cảnh diễn ra ngoài trời, không có đại sảnh, bạn có còn thấy ngột ngạt không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Sự Thật đứng giữa những pho tượng đá, gần như cũng là một pho tượng. Bạn thấy điều đó thế nào?",
   "Nếu Sự Thật mặc áo như mọi người, bạn có nhận ra cô ngay không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Bất công", "Bạn thấy sự bất công.", q("Q3A.2_A")),
   ("Ngột ngạt", "Bạn thấy sự ngột ngạt.", q("Q3A.2_B")),
   ("Giận dữ", "Bạn thấy sự giận dữ.", q("Q3A.2_C")),
   ("Hy vọng", "Bạn thấy chút hy vọng ở phía Sự Thật.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy bất công, ngột ngạt, hy vọng cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự bất công hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở người bị kéo", "Bạn thấy nó ở chàng trai bị kéo lê.", None),
   ("Ở nhà vua", "Bạn thấy nó ở nhà vua chỉ nghe mà không nhìn.", None),
   ("Ở đám đông", "Bạn thấy nó ở cả đám người tiếp tay.", None),
 ], fb="Bất công ở đây là một dây chuyền nhiều người.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Cảm giác ngột ngạt ấy làm bạn thấy thế nào?", [
   ("Muốn thoát ra", "Bạn muốn thoát ra khỏi đại sảnh.", None),
   ("Bức bối", "Bạn thấy bức bối.", None),
   ("Tò mò", "Bạn tò mò vì sao lại ngột ngạt.", None),
 ], fb="Ngột ngạt có thể đến từ cả câu chuyện lẫn không gian.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác ngột ngạt rõ hơn. Đó là chi tiết nào?", [
   ("Cột đá vây quanh", "Bạn chọn những cột đá vây quanh.", q("Q3A.4")),
   ("Hai người bám tai vua", "Bạn chọn hai người bám tai nhà vua.", q("Q3A.4")),
   ("Lời đồn lan đi", "Bạn chọn cách lời đồn lan đi; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự giận dữ hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ngọn đuốc", "Bạn thấy nó ở ngọn đuốc.", None),
   ("Ở người áo đen", "Bạn thấy nó ở người đàn ông râu đen.", None),
   ("Ở chính mình", "Bạn thấy nó trong chính mình khi nhìn tranh.", None),
 ], fb="Lucian tả Vu Khống đầy giận dữ, tay cầm đuốc cháy.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Chút hy vọng ấy đến từ đâu, theo bạn?", [
   ("Từ Sự Thật", "Bạn thấy nó từ Sự Thật chỉ lên trời.", None),
   ("Từ Hối Hận", "Bạn thấy nó từ bà già ngoảnh lại nhìn.", None),
   ("Từ bầu trời", "Bạn thấy nó từ bầu trời xanh ngoài vòm.", None),
 ], fb="Câu chuyện thật của Apelles kết thúc bằng việc ông được minh oan.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ phải sang trái, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ dối trá đến sự thật", "Bạn thấy từ nhà vua bị lừa đến Sự Thật.", None),
   ("Từ ồn ào đến im lặng", "Bạn thấy từ đám đông ồn ào đến góc im lặng.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ phải sang trái một lần nữa nhé.", None),
 ], fb="Thứ tự các nhân vật là thứ tự của câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại chàng trai", "Bạn muốn nhìn lại chàng trai, mình cùng quay về giữa tranh nhé.", b("BRANCH_2C")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Lời đồn và sự thật", "Bạn chọn nghĩ về cách lời vu khống lan đi.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Botticelli dựng lại một bức tranh cổ kể về lời vu khống. Theo bạn, ông vẽ để kể lại một câu chuyện xưa hay để nói về thời của mình?", [
   ("Kể chuyện xưa", "Bạn thấy ông kể lại một câu chuyện xưa.", None),
   ("Nói về thời mình", "Bạn thấy ông muốn nói về thời của mình.", None),
   ("Cả hai", "Bạn thấy ông làm cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Nhiều người đoán Botticelli nghĩ tới một người bị vu khống cụ thể, nhưng không ai chắc.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh có ám chỉ ai không", "C10")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy sự bất công.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng bị hiểu lầm sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý nhà vua, người để ý chàng trai, người để ý Sự Thật.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng ngay trước đại sảnh, như một người vừa bước vào phòng xử. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một nhân chứng", "Bạn thấy mình như một nhân chứng.", q("Q3B.2_A")),
   ("Như một thẩm phán", "Bạn thấy mình như người phải phán xử.", q("Q3B.2_B")),
   ("Như người qua đường", "Bạn thấy mình chỉ là người qua đường.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là nhân chứng, bạn sẽ kể lại điều mình thấy cho ai?", [
   ("Cho nhà vua", "Bạn sẽ kể cho nhà vua.", None),
   ("Cho chàng trai", "Bạn sẽ kể cho chàng trai.", None),
   ("Cho mọi người", "Bạn sẽ kể cho tất cả mọi người.", None),
 ], fb="Người xem thấy được điều nhà vua không thấy.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn là người phán xử, bạn sẽ hỏi ai trước tiên?", [
   ("Chàng trai", "Bạn sẽ hỏi chàng trai trước.", None),
   ("Vu Khống", "Bạn sẽ hỏi người tố cáo trước.", None),
   ("Sự Thật", "Bạn sẽ hỏi người đứng xa nhất trước.", None),
 ], fb="Một người phán xử tốt nghe cả hai phía.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Người qua đường thấy một người bị kéo lê mà không dừng lại. Bạn thấy điều đó thế nào?", [
   ("Đáng trách", "Bạn thấy đáng trách.", None),
   ("Dễ hiểu", "Bạn thấy dễ hiểu, ai cũng sợ liên lụy.", None),
   ("Mình sẽ dừng lại", "Bạn nghĩ mình sẽ dừng lại.", None),
 ], fb="Đứng ngoài cũng là một lựa chọn.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng pho tượng chiến binh trong hốc tường quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Ta thấy hết", "Bạn nghe pho tượng nói nó thấy hết mọi chuyện.", None),
   ("Ta không cử động được", "Bạn nghe pho tượng than không cử động được.", None),
   ("Mình không đoán được", "Một pho tượng thì khó nói, có lẽ nó để người xem tự nghe.", None),
 ], fb="Cho một pho tượng cất lời là cách bước vào câu chuyện từ một góc lạ.", d=q("Q3B.5")),
 "Q3B.5": Q("Bức tranh nhỏ, có lẽ Botticelli vẽ cho chính mình rồi đem tặng một người bạn. Bạn thấy một bức tranh riêng tư như vậy khác tranh treo nhà thờ thế nào?", [
   ("Thật lòng hơn", "Bạn thấy nó thật lòng hơn.", None),
   ("Như một lời tâm sự", "Bạn thấy nó như một lời tâm sự.", None),
   ("Không khác lắm", "Bạn thấy không khác lắm.", None),
 ], fb="Tranh vẽ cho riêng mình thường mang nỗi niềm riêng của họa sĩ.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi Botticelli vẽ cho ai", "C9")),
}

B3C = {
 "Q3C.1": Q("Lời vu khống đi qua nhiều người: Đố Kỵ dẫn đường, Âm Mưu và Lừa Lọc chải chuốt, Ngu Dốt và Nghi Ngờ nói vào tai vua. Bạn thấy lời đồn lan đi như thế nào?", [
   ("Như một dây chuyền", "Bạn thấy nó như một dây chuyền.", q("Q3C.2_A")),
   ("Càng đi càng đẹp", "Bạn thấy nó càng đi càng được tô vẽ.", q("Q3C.2_B")),
   ("Nhờ người nghe dễ tin", "Bạn thấy nó sống nhờ người nghe dễ tin.", q("Q3C.2_C")),
 ], fb="Bức tranh như một sơ đồ về cách lời vu khống hoạt động.",
    **trig("Người dùng hỏi các nhân vật là ai", "C4")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn nghe một lời đồn về ai đó. Bạn có kiểm tra trước khi tin không?", [
   ("Có", "Bạn đã kiểm tra trước khi tin.", None),
   ("Không", "Bạn đã tin ngay.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Lời vu khống được chải tóc, mặc áo đẹp trước khi đến tai vua. Ngày nay, bạn thấy lời đồn được 'chải chuốt' bằng gì?", [
   ("Bằng hình ảnh", "Bạn thấy bằng hình ảnh, video.", None),
   ("Bằng lời lẽ hay", "Bạn thấy bằng lời lẽ hay.", None),
   ("Bằng số đông", "Bạn thấy bằng việc nhiều người chia sẻ.", None),
 ], fb="Câu hỏi này vẫn còn nguyên với thời của mình.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nhà vua có tai lừa: nghe nhiều mà không suy xét. Bạn thấy lỗi thuộc về người nói hay người nghe?", [
   ("Người nói", "Bạn thấy lỗi ở người nói.", None),
   ("Người nghe", "Bạn thấy lỗi ở người nghe.", None),
   ("Cả hai", "Bạn thấy lỗi ở cả hai.", None),
 ], fb="Lucian viết về vu khống để cảnh báo cả người nghe.", d=q("Q3C.6"),
    **trig("Người dùng hỏi vì sao nhà vua có tai lừa", "C5")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như một câu chuyện về lời đồn và sự thật. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một câu chuyện về lời đồn và sự thật. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại nhà vua", "Bạn muốn nhìn lại nhà vua, mình cùng quay về chiếc ngai nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C9"]}),
   ("Apelles bị vu khống thế nào?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Dựng lại một bức tranh đã mất?", "", q("Q3D.2_C"), {"context": ["C3"]}),
   ("Ai là ai trong tranh?", "", q("Q3D.2_D"), {"context": ["C4", "C5", "C6"]}),
   ("Tượng và phù điêu?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Vì sao thấy ngột ngạt?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Có ám chỉ ai không?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Tranh nhỏ, có lẽ Botticelli vẽ cho chính mình rồi tặng một người bạn chủ ngân hàng. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó riêng tư hơn", "Bạn thấy bức tranh riêng tư hơn.", S4),
   ("Có, thấy nó như lời nhắn", "Bạn thấy bức tranh như một lời nhắn gửi bạn.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bức tranh dành cho ai giúp mình đoán ý họa sĩ."),
 "Q3D.2_B": Q("Apelles bị một họa sĩ đối thủ tố cáo, suýt bị xử tử, rồi được minh oan và vẽ tranh trút nỗi uất ức. Bạn có muốn nhìn lại đám người dẫn lời vu khống không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về nhóm người ở giữa nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Tranh gốc của Apelles đã mất, chỉ còn lời tả của Lucian; Botticelli dựng lại gần như từng chi tiết. Bạn thấy việc vẽ lại một bức tranh chỉ từ lời tả thế nào?", [
   ("Như giải đố", "Bạn thấy như giải một câu đố.", S4),
   ("Rất táo bạo", "Bạn thấy rất táo bạo.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là một chuyện hiếm có.", S4),
 ], fb="Một đoạn văn đã giữ được một bức tranh suốt gần hai nghìn năm."),
 "Q3D.2_D": Q("Sự Thật, Hối Hận, Âm Mưu, chàng trai, Vu Khống, Lừa Lọc, Đố Kỵ, nhà vua tai lừa, Ngu Dốt và Nghi Ngờ. Bạn có muốn nhìn lại nhà vua không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về chiếc ngai nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Mỗi nhân vật là một bước trong câu chuyện vu khống."),
 "Q3D.2_E": Q("Sự Thật mượn dáng thần Vệ Nữ, pho tượng chiến binh mượn từ bích họa của Castagno, dưới ngai có gia đình nhân mã của Zeuxis. Bạn thấy chỗ mượn nào thú vị nhất?", [
   ("Sự Thật như thần Vệ Nữ", "Bạn thấy Sự Thật mượn dáng thần Vệ Nữ thú vị nhất.", None),
   ("Gia đình nhân mã", "Bạn thấy gia đình nhân mã thú vị nhất.", None),
   ("Pho tượng chiến binh", "Bạn thấy pho tượng chiến binh thú vị nhất.", None),
 ], fb="Đại sảnh là một bảo tàng nhỏ của những thứ Botticelli yêu thích.", d=S4),
 "Q3D.2_F": Q("Kiến trúc dồn về hai điểm tụ khác nhau, đám người đi ngang, nhân vật gầy dài khác hẳn tượng. Theo bạn, điều gì làm bạn thấy ngột ngạt nhất?", [
   ("Không gian", "Bạn thấy không gian ngột ngạt nhất.", S4),
   ("Đám người", "Bạn thấy đám người ngột ngạt nhất.", S4),
   ("Câu chuyện", "Bạn thấy chính câu chuyện ngột ngạt nhất.", S4),
 ], fb="Cảm giác của người xem có thể đến từ những điều rất kỹ thuật."),
 "Q3D.2_G": Q("Có người đoán bức tranh nói về chính Botticelli, có người nghĩ tới tu sĩ Savonarola, nhưng không ai chắc. Bạn nghiêng về cách đọc nào?", [
   ("Nói về chính họa sĩ", "Bạn nghiêng về việc họa sĩ nói về mình.", S4),
   ("Nói về Savonarola", "Bạn nghiêng về Savonarola.", S4),
   ("Chỉ là chuyện cổ", "Bạn nghĩ đó chỉ là chuyện cổ.", S4),
 ], fb="Một bức tranh không lời có thể chứa nhiều cách đọc."),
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
   ("Qua mắt nhà vua", "Bạn nhìn từ nhà vua: chỉ nghe tiếng thì thầm bên tai.", None),
   ("Qua mắt Hối Hận", "Bạn nhìn từ bà già áo đen: biết mọi chuyện đã sai.", None),
   ("Qua mắt Ngu Dốt", "Bạn nhìn từ người thì thầm: tin chắc điều mình nói.", None),
   ("Qua mắt chàng trai", "Bạn nhìn từ dưới sàn: chỉ thấy chân người và bậc đá.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước một người bị kéo lê ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn nhà vua tai lừa, hai người thì thầm bám lấy tai ông.",
  "Bạn đã để ý Vu Khống được chải tóc đẹp đẽ, ngọn đuốc cháy giữa ban ngày.",
  "Bạn nhớ chàng trai bị kéo lê trên sàn, hai tay chắp lại cầu xin.",
  "Bạn đã nhìn Hối Hận ngoảnh lại, và Sự Thật trần trụi chỉ tay lên trời.",
  "Bạn nhớ đại sảnh đá trắng đầy tượng, ngoài vòm là biển phẳng lặng.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
