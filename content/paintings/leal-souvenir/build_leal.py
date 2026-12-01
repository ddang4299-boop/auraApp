"""Kịch bản Socratic cho Léal Souvenir (Jan van Eyck, 1432), viết theo luồng Mona_Lisa / Landscape_with_St_Jerome.
Chạy: python build_leal.py <MuseumApp root>  -> content/paintings/leal-souvenir/script.json"""
import copy
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("ms", ROOT / "tools" / "make_script.py")
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)

S4 = {"type": "stage", "id": "STAGE_4"}


def q(i): return {"type": "question", "id": i}
def b(i): return {"type": "branch", "id": i}


def Q(text, opts=(), fb="", d=None, itype=None, **kw):
    """opts: (label, feedback[, next[, extra]])"""
    out = {"text": text, "input_type": itype or ("choice_with_free_input" if opts else "free_text")}
    if opts:
        os_ = []
        for k, o in enumerate(opts):
            od = {"id": "ABCDEFGHIJ"[k], "label": o[0]}
            if len(o) > 2 and o[2]:
                od["next"] = o[2]
            if o[1]:
                od["feedback"] = o[1]
            if len(o) > 3 and o[3]:
                od.update(o[3])
            os_.append(od)
        out["options"] = os_
        if len(os_) > 5:
            out["max_options_exception"] = True
    if fb:
        out["feedback"] = fb
    if d:
        out["default_next"] = d
    out.update(kw)
    return out


def trig(cond, *codes):
    return {"context_trigger": {"condition": cond, "context": list(codes)}}


CL = {"entry_hint": "color_light"}

# =============================================================================== STAGE 1
s1 = {
 "Q1": Q("Hãy dành vài giây nhìn toàn bộ bức tranh, từ gương mặt xuống tới bờ tường đá phía dưới, chưa cần tìm chi tiết nào cả. "
         "Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
    ("Nghiêm nghị, trầm lặng", "Cảm giác trầm lặng ấy có cơ sở: ông đứng yên trên nền tối, môi khép lại, không một cử động thừa.", q("Q1.1_A")),
    ("Bí ẩn, khó đoán", "Nhiều người cũng thấy vậy: ông không nhìn thẳng vào mình, và quanh ông có những dòng chữ chưa biết nói gì.", q("Q1.1_B")),
    ("Chân thật, gần gũi", "Gương mặt này không được làm đẹp đi, nên ông trông như một người mình có thể gặp ngoài phố.", q("Q1.1_C")),
    ("Buồn, xa xăm", "Cảm giác xa xăm ấy có thể đến từ ánh mắt nhìn đi nơi khác và khoảng tối bao quanh ông.", q("Q1.1_D")),
    ("Trang trọng", "Chiếc khăn xanh, chiếc áo đỏ và dòng chữ lớn khắc trên đá đều góp vào vẻ trang trọng ấy.", q("Q1.1_E")),
    ("Tò mò, như có một lời nhắn", "Bức tranh này đúng là có chữ, cả trên đá lẫn trên cuộn giấy, như đang muốn nói điều gì đó.", q("Q1.1_F")),
    ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm rồi xem điều gì hiện ra.", q("Q1.1_G")),
    ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Vẻ trầm lặng thường hiện ra từ những chi tiết rất nhỏ. Bạn thử nhìn lại một lượt nhé: điều gì khiến bạn thấy ông nghiêm nghị, trầm lặng?", [
    ("Đôi môi mím lại", "Đôi môi khép chặt là một trong những chỗ giữ vẻ lặng im của gương mặt.", b("BRANCH_2A")),
    ("Ánh mắt nhìn sang bên", "Ánh mắt không hướng về mình khiến ông như đang chìm trong suy nghĩ riêng.", b("BRANCH_2A")),
    ("Chiếc khăn ôm quanh đầu", "Chiếc khăn quấn gọn quanh đầu làm gương mặt ông như được đóng khung lại.", b("BRANCH_2B")),
    ("Nền tối phía sau", "Nền tối gần như đen làm mọi thứ quanh ông lặng đi.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem vẻ trầm lặng ấy nằm ở đâu trên tranh nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Cảm giác khó đoán ấy rất đáng để mình cùng nhìn kỹ hơn. Theo bạn, điều gì trong bức tranh tạo ra cảm giác đó?", [
    ("Ánh mắt không nhìn mình", "Một người ở rất gần mà lại nhìn đi nơi khác thường khiến mình tò mò ông đang nghĩ gì.", b("BRANCH_2A")),
    ("Cuộn giấy có chữ trong tay", "Cuộn giấy nhỏ có vài nét chữ ở mặt ngoài đúng là một chi tiết khó đoán.", b("BRANCH_2C")),
    ("Những dòng chữ trên bờ tường", "Ba dòng chữ trên đá, có dòng viết bằng chữ cái lạ, rất dễ khiến người xem thắc mắc.", b("BRANCH_2D")),
    ("Không thể chỉ ra một chi tiết cụ thể", "Có khi cảm giác bí ẩn đến từ cả bức tranh, mình cùng lùi lại nhìn tổng thể nhé.", b("BRANCH_2E")),
 ], fb="Cảm giác khó đoán thường có một chỗ bắt đầu, mình cùng đi tìm nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Có những bức chân dung khiến mình thấy như đang gặp một người quen ngoài phố. Bạn cảm thấy sự chân thật ấy rõ nhất ở đâu?", [
    ("Những nét mặt rất bình thường", "Gò má, nếp nhăn, sống mũi đều được giữ nguyên như ngoài đời, không tô vẽ thêm.", b("BRANCH_2A")),
    ("Đôi mắt", "Đôi mắt được vẽ kỹ tới mức như còn ánh ướt, nên trông rất sống.", b("BRANCH_2A")),
    ("Bàn tay cầm cuộn giấy", "Một bàn tay đang cầm một vật nhỏ là cử chỉ rất đời thường.", b("BRANCH_2C")),
    ("Chiếc khăn và chiếc áo", "Lớp len, lớp lông, nếp vải đều trông như sờ được, nên cả con người cũng thật hơn.", b("BRANCH_2B")),
 ], fb="Mình cùng nhìn gần vào chỗ khiến bạn thấy ông thật nhất nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Đôi khi một bức tranh khiến mình chùng lòng mà chưa rõ vì sao. Bạn thử lần theo cảm giác ấy nhé: nó đến từ đâu?", [
    ("Ánh mắt nhìn xa", "Ánh mắt nhìn về một nơi ngoài khung tranh dễ gợi cảm giác xa xăm.", b("BRANCH_2A")),
    ("Vết nứt và chỗ sứt trên đá", "Những vết nứt và chỗ sứt trên đá đúng là mang một vẻ cũ kỹ, mòn mỏi.", b("BRANCH_2D")),
    ("Nền tối bao quanh", "Khoảng tối không có gì quanh ông có thể khiến ông trông đơn độc.", b("BRANCH_2E"), CL),
    ("Tổng thể bức tranh", "Có khi nỗi buồn nằm ở cách mọi thứ được sắp đặt, mình cùng lùi lại nhìn nhé.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo cảm giác ấy trên bức tranh nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác trang trọng có thể đến từ nhiều thứ trong một bức chân dung. Với bạn, điều gì đã tạo nên cảm giác đó?", [
    ("Chiếc khăn và trang phục", "Chiếc khăn len xanh và chiếc áo đỏ viền lông đều là những thứ được chọn kỹ.", b("BRANCH_2B")),
    ("Dòng chữ lớn trên đá", "Những con chữ lớn trông như khắc vào đá gợi cảm giác của một tấm bia.", b("BRANCH_2D")),
    ("Gương mặt nghiêm", "Gương mặt không cười, đôi môi khép lại góp nhiều vào vẻ trang trọng.", b("BRANCH_2A")),
    ("Cách sắp xếp chặt chẽ", "Người đàn ông chiếm gần hết khung, bờ tường cắt ngang phía dưới, mọi thứ đều ngay ngắn.", b("BRANCH_2E")),
 ], fb="Mình cùng xem vẻ trang trọng ấy được tạo ra thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Cảm giác 'có điều gì muốn nói' thường đến khi mắt mình bắt được một manh mối. Manh mối ấy nằm ở đâu?", [
    ("Dòng chữ trên bờ tường", "Dòng chữ lớn nhất tranh nằm ngay phía dưới, khó mà không để ý.", b("BRANCH_2D")),
    ("Cuộn giấy trong tay", "Cuộn giấy nhỏ có chữ ở mặt ngoài như đang chờ ai đó đọc.", b("BRANCH_2C")),
    ("Ánh mắt nhìn sang bên", "Ánh mắt hướng đi nơi khác như đang nghĩ về một người, một điều gì đó.", b("BRANCH_2A")),
    ("Màu sắc và ánh sáng", "Ánh sáng rơi đúng lên những chỗ họa sĩ muốn mình nhìn, đó cũng là một cách 'nói'.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo manh mối ấy nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
    ("Gương mặt", "Mình cùng nhìn gần vào gương mặt nhé.", b("BRANCH_2A")),
    ("Chiếc khăn và trang phục", "Mình cùng nhìn chiếc khăn và chiếc áo nhé.", b("BRANCH_2B")),
    ("Bàn tay và cuộn giấy", "Mình cùng nhìn bàn tay và cuộn giấy nhé.", b("BRANCH_2C")),
    ("Phần đá phía dưới tranh", "Mình cùng nhìn bờ tường đá và những dòng chữ nhé.", b("BRANCH_2D")),
    ("Bố cục và ánh sáng", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}
REF = ms.refs()
h = copy.deepcopy(REF["ML"]["stages"]["STAGE_1"]["questions"]["Q1.1_H"])
h["routing_rules"][-1]["next"] = q("Q1.1_G")
s1["Q1.1_H"] = h

# =============================================================================== STAGE 2
b2a = {
 "Q2A.1": Q("Mình cùng nhìn gần vào gương mặt ông ấy nhé. Trên gương mặt này, điều gì giữ mắt bạn lại đầu tiên?", [
    ("Đôi mắt", "Đôi mắt là chỗ được vẽ kỹ nhất trên gương mặt này.", q("Q2A.2_A")),
    ("Hướng ánh mắt nhìn", "Hướng nhìn đáng để ý: ông không nhìn về phía mình.", q("Q2A.2_B")),
    ("Đôi môi mím lại", "Đôi môi khép chặt là một chi tiết nhỏ nhưng nói nhiều về vẻ mặt.", q("Q2A.2_C")),
    ("Những nét mặt rất bình thường", "Gương mặt này không đẹp theo kiểu tranh vẽ, và chính điều đó khiến nó đáng nhìn.", q("Q2A.2_D")),
 ], fb="Gương mặt là nơi người xem thường dừng lại lâu nhất trước một bức chân dung."),
 "Q2A.2_A": Q("Bạn thử nhìn thật gần vào đôi mắt, chỗ ánh sáng chạm vào lòng mắt. Đôi mắt ấy cho bạn cảm giác thế nào?", [
    ("Tỉnh táo", "Ánh sáng nhỏ trong lòng mắt làm đôi mắt trông rất tỉnh.", None),
    ("Mệt mỏi", "Mí mắt hơi trĩu và vùng da quanh mắt có thể gợi cảm giác mệt.", None),
    ("Đang nghĩ ngợi", "Đôi mắt không dừng ở vật gì cụ thể nên trông như đang nghĩ.", None),
    ("Ươn ướt, như sắp khóc", "Lòng mắt có ánh ướt thật, nên cảm giác ấy có chỗ dựa trên tranh.", None),
    ("Khó nói", "Khó gọi tên cũng là một cảm nhận, mình nhìn kỹ thêm chút nữa nhé.", None),
 ], fb="Đôi mắt giữ lại rất nhiều cảm xúc, mỗi người lại đọc ra một kiểu.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Cảm giác ấy hẳn được gợi ra từ một điểm cụ thể. Theo bạn, nó đến từ đâu?", [
    ("Ánh sáng trong lòng mắt", "Điểm sáng nhỏ ấy làm đôi mắt như đang sống.", None),
    ("Mí mắt và nếp nhăn quanh mắt", "Những nếp da quanh mắt được vẽ rất kỹ, như của một người thật.", None),
    ("Lông mày gần như không thấy", "Lông mày rất mờ khiến vùng mắt trông trống trải, khác hẳn nhiều gương mặt khác.", None),
    ("Cả gương mặt cộng lại", "Có khi cảm xúc không nằm ở một chỗ mà ở cả gương mặt.", None),
 ], fb="Tìm ra chỗ cảm xúc bắt đầu là bước khó nhất khi nhìn một gương mặt.", d=q("Q2A.4_A"),
    **trig("Người dùng nhắc tới độ tỉ mỉ, chi tiết của gương mặt, đôi mắt", "C8")),
 "Q2A.4_A": Q("Mình thử một thí nghiệm nhỏ nhé: lấy tay che phần dưới gương mặt, chỉ để lại đôi mắt. Chỉ nhìn đôi mắt thôi, cảm giác ban đầu của bạn có còn nguyên không?", [
    ("Vẫn như cũ", "Vậy là đôi mắt tự nó đã giữ phần lớn cảm xúc của gương mặt.", q("Q2A.5_A")),
    ("Khác đi", "Phần bị che hẳn cũng đang góp tiếng nói vào cảm xúc ấy.", q("Q2A.6_A")),
    ("Không chắc", "Không chắc cũng không sao, mình thử so từng phần nhé.", q("Q2A.6_A")),
 ], fb="Che bớt một phần là cách để biết mỗi phần của gương mặt đang nói gì."),
 "Q2A.5_A": Q("Nếu chỉ đôi mắt đã đủ nói lên cảm xúc ấy, bạn thử đặt cho ánh mắt này một từ nhé. Từ nào hợp nhất?", [
    ("Trầm tư", "Trầm tư hợp với một ánh mắt không dừng ở đâu cả.", None),
    ("Lặng lẽ", "Lặng lẽ là từ nhiều người nghĩ tới khi nhìn đôi mắt này.", None),
    ("Xa xăm", "Xa xăm hợp với hướng nhìn đi ra ngoài khung tranh.", None),
    ("Điềm tĩnh", "Điềm tĩnh hợp với đôi mắt mở vừa phải, không nhíu lại.", None),
 ], fb="Đặt tên cho một ánh mắt là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2A.6_A": Q("Vậy phần còn lại của gương mặt cũng góp tiếng nói. Theo bạn, phần nào đã làm cảm giác thay đổi?", [
    ("Đôi môi mím", "Đôi môi khép chặt có thể làm ánh mắt trông nghiêm hơn.", None),
    ("Gò má và nếp nhăn", "Những nếp nhăn kể về tuổi tác và những năm tháng đã qua.", None),
    ("Chiếc khăn ôm quanh mặt", "Chiếc khăn như một khung tối bao quanh, làm gương mặt nổi lên.", None),
    ("Mình chưa rõ", "Chưa rõ cũng không sao, cảm nhận đôi khi đến từ cả tổng thể.", None),
 ], fb="Mỗi phần của gương mặt góp một chút vào cảm xúc chung.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử lần theo hướng mắt ông, chếch sang phía bên trái bức tranh. Bạn nghĩ ông đang nhìn về đâu?", [
    ("Một người đứng cạnh", "Có thể lắm: ánh mắt ông như đang dừng ở một ai đó ngoài khung tranh.", None),
    ("Một điểm xa ngoài khung tranh", "Ánh mắt hướng ra xa khiến không gian như rộng thêm về phía trái.", None),
    ("Không nhìn gì, đang nghĩ", "Ánh mắt không dừng lại ở vật gì thường là ánh mắt của người đang nghĩ.", None),
    ("Khó đoán", "Không biết ông nhìn gì cũng là một phần của vẻ bí ẩn.", None),
 ], fb="Hướng nhìn của nhân vật thường dẫn mắt người xem đi theo.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ông không nhìn thẳng vào bạn. Điều đó khiến bạn thấy mình ở vị trí nào khi đứng trước bức tranh?", [
    ("Một người quan sát lặng lẽ", "Không bị nhìn lại, mình có thể nhìn ông lâu hơn, kỹ hơn.", None),
    ("Một người bị phớt lờ", "Cảm giác bị phớt lờ cho thấy ánh mắt trong tranh có sức tác động thật.", None),
    ("Một người mới gặp ông lần đầu", "Lần gặp đầu thường có chút giữ khoảng cách, như ánh mắt này.", None),
    ("Không cảm thấy gì đặc biệt", "Có người thấy thoải mái khi nhân vật không nhìn mình, như một tấm ảnh chụp lén.", None),
 ], fb="Ánh mắt của nhân vật quyết định khá nhiều vị trí của người xem.", d=q("Q2A.4_B")),
 "Q2A.4_B": Q("Mình thử tưởng tượng ông quay lại nhìn thẳng vào bạn. Bức tranh khi ấy sẽ khác đi thế nào?", [
    ("Gần gũi hơn", "Một ánh mắt nhìn thẳng thường kéo người xem lại gần.", None),
    ("Căng thẳng hơn", "Bị nhìn thẳng có khi khiến mình muốn lùi lại một bước.", None),
    ("Mất đi vẻ bí ẩn", "Khi biết ông nhìn ai, phần khó đoán có lẽ sẽ mất đi.", None),
    ("Không khác mấy", "Với bạn, vẻ mặt quan trọng hơn hướng nhìn.", None),
 ], fb="Tưởng tượng một thay đổi nhỏ là cách để thấy chi tiết ấy quan trọng thế nào.", d=b("BRANCH_3B")),
 "Q2A.2_C": Q("Bạn thử nhìn kỹ đôi môi khép chặt nhé. Đôi môi ấy gợi cho bạn điều gì?", [
    ("Đang kìm nén điều gì", "Đôi môi mím lại đúng là dáng của người đang giữ lời.", None),
    ("Quyết tâm", "Môi khép chặt cũng có thể là dấu hiệu của sự cương quyết.", None),
    ("Bình thản", "Đôi môi không cong lên cũng không trễ xuống, nên trông khá bình thản.", None),
    ("Hơi buồn", "Khóe môi không cười có thể gợi một nỗi buồn nhẹ.", None),
    ("Khó nói", "Khó nói cũng là một cảm nhận, mình thử so với đôi mắt nhé.", None),
 ], fb="Đôi môi thường lộ ra cảm xúc mà người ta không định nói.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bạn thử nhìn đôi môi và đôi mắt cùng lúc nhé. Hai phần ấy có đang nói cùng một điều không?", [
    ("Có", "Khi mắt và miệng cùng một ý, gương mặt trông nhất quán và dễ đọc hơn.", b("BRANCH_3A")),
    ("Không", "Khi mắt và miệng nói hai điều khác nhau, gương mặt thường khó đoán hơn.", q("Q2A.4_C")),
    ("Mình không chắc", "Không chắc cũng là một cách thấy gương mặt này phức tạp.", q("Q2A.4_C")),
 ], fb="So từng phần của gương mặt giúp mình thấy những lớp cảm xúc khác nhau."),
 "Q2A.4_C": Q("Khi mắt và miệng nói hai điều khác nhau, gương mặt có vẻ như đang giữ lại điều gì đó. Bạn nghĩ đó có thể là gì?", [
    ("Một nỗi lo", "Một nỗi lo giấu kín có thể làm môi mím lại mà mắt vẫn nhìn xa.", None),
    ("Một kỷ niệm", "Một kỷ niệm có thể khiến ánh mắt trôi đi nơi khác.", None),
    ("Một tính toán công việc", "Vẻ chăm chú, không biểu lộ cũng hợp với người đang suy tính.", None),
    ("Không giữ gì, chỉ là vẻ mặt tự nhiên", "Có người vốn có gương mặt kín đáo như vậy, không có gì phải giấu.", None),
 ], fb="Mỗi cách đoán là một câu chuyện bạn tự kể về người đàn ông này.", d=b("BRANCH_3A")),
 "Q2A.2_D": Q("Bạn thử nhìn gương mặt như nhìn một người lạ ngoài phố: gò má, nếp nhăn, sống mũi. Gương mặt ấy có điểm gì khiến bạn chú ý?", [
    ("Rất bình thường, không đẹp cũng không xấu", "Một gương mặt bình thường như vậy rất hiếm trong những bức chân dung xưa.", None),
    ("Có vẻ từng trải", "Những nếp nhăn và làn da được vẽ kỹ gợi một người đã đi qua nhiều năm tháng.", None),
    ("Hiền lành", "Nét mặt không gay gắt, không kiêu ngạo nên dễ gợi vẻ hiền.", None),
    ("Có vẻ mệt mỏi", "Vùng quanh mắt và gò má có thể khiến ông trông hơi mệt.", None),
 ], fb="Nhìn một gương mặt như một người thật là cách tốt để bắt đầu.", d=q("Q2A.3_D")),
 "Q2A.3_D": Q("Họa sĩ đã không làm gương mặt ấy đẹp hơn ngoài đời. Theo bạn, vẽ một người đúng như họ vốn là thì được gì và mất gì?", [
    ("Được sự chân thật", "Sự chân thật khiến mình tin rằng người này đã từng sống thật.", None),
    ("Được cảm giác gần gũi", "Một gương mặt bình thường giống những người quanh mình hơn.", None),
    ("Mất đi vẻ trang trọng", "Không được tô đẹp, bức chân dung có thể bớt vẻ oai nghiêm.", None),
    ("Mình chưa nghĩ tới", "Câu hỏi này cũng không dễ, mình cứ để nó ở lại trong đầu nhé.", None),
 ], fb="Vẽ thật hay vẽ đẹp là câu hỏi mà rất nhiều họa sĩ đã phải chọn.", d=q("Q2A.4_D"),
    **trig("Người dùng hỏi vì sao vẽ chân thật, không tô đẹp, hay vì sao bức tranh quan trọng", "C7")),
 "Q2A.4_D": Q("Bạn đã nhìn kỹ những nét mặt của ông. Bạn có muốn nhìn gần thêm vào đôi mắt không?", [
    ("Có", "Mình cùng nhìn gần đôi mắt nhé.", q("Q2A.2_A")),
    ("Mình muốn đi tiếp", "Được, mình cùng ghép những gì đã thấy lại nhé.", b("BRANCH_3A")),
 ], fb="Nhìn lại một chỗ lần thứ hai đôi khi cho thấy điều lần đầu bỏ qua."),
}

b2b = {
 "Q2B.1": Q("Giờ mình rời gương mặt để nhìn những gì ông mặc nhé. Trong trang phục của ông, điều gì nổi bật nhất với bạn?", [
    ("Chiếc khăn xanh lục quấn trên đầu", "Chiếc khăn chiếm gần hết phần trên bức tranh, khó mà không để ý.", q("Q2B.2_A")),
    ("Dải khăn buông dài xuống trước ngực", "Dải khăn ấy chạy từ trên đầu xuống gần tới bờ tường, một đường rất dài.", q("Q2B.2_B")),
    ("Chiếc áo đỏ", "Màu đỏ của áo là mảng màu ấm nhất trong tranh.", q("Q2B.2_CD")),
    ("Viền lông ở cổ áo", "Viền lông nâu ở cổ là một chi tiết nhỏ mà rất mềm.", q("Q2B.2_CD")),
 ], fb="Trang phục thường kể khá nhiều về người mặc."),
 "Q2B.2_A": Q("Bạn thử nhìn những nếp vải của chiếc khăn quấn quanh đầu. Chiếc khăn trông như thế nào với bạn?", [
    ("Dày và ấm", "Những nếp vải dày, mềm làm chiếc khăn trông như len thật.", None),
    ("Gọn gàng, cẩn thận", "Khăn quấn khít quanh đầu, không một lọn tóc nào lòi ra.", None),
    ("Khá cầu kỳ", "Vòng khăn cuộn quanh đầu cộng với dải vải buông xuống đúng là không đơn giản.", None),
    ("Hơi nặng nề", "Khối khăn lớn so với gương mặt có thể khiến bạn thấy nặng.", None),
 ], fb="Nhìn chất liệu là một cách để cảm nhận bức tranh bằng cả xúc giác.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Chiếc khăn ôm sát quanh đầu và che gần hết mái tóc. Nó khiến gương mặt ông trông ra sao?", [
    ("Nổi bật hơn", "Khối xanh tối bao quanh làm làn da sáng của gương mặt nổi hẳn lên.", None),
    ("Nhỏ lại", "Khăn lớn bao quanh có thể khiến gương mặt trông nhỏ hơn.", None),
    ("Nghiêm hơn", "Không thấy tóc, gương mặt trông gọn và nghiêm hơn.", None),
    ("Không ảnh hưởng nhiều", "Với bạn, gương mặt tự nó đã đủ mạnh.", None),
 ], fb="Chiếc khăn như một khung tranh nhỏ ôm lấy gương mặt.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi đây là mũ gì, khăn gì, trang phục thời nào", "C9")),
 "Q2B.2_B": Q("Bạn thử đưa mắt theo dải khăn, từ trên đầu xuống tới bờ tường. Đường đi của dải khăn khiến bạn để ý điều gì?", [
    ("Nó nối phần đầu với bờ tường", "Dải khăn như một sợi dây nối gương mặt với dòng chữ phía dưới.", None),
    ("Nó dẫn mắt mình xuống dòng chữ", "Mắt đi theo dải khăn thì sẽ dừng ngay ở bờ tường có chữ.", None),
    ("Nó làm dáng người dài hơn", "Đường dọc của dải khăn làm hình người trông thon và cao hơn.", None),
    ("Trước đó mình không để ý", "Nhiều người cũng bỏ qua dải khăn này lúc đầu.", None),
 ], fb="Những đường dài trong tranh thường dẫn mắt người xem đi.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Mình thử tưởng tượng dải khăn ấy bị cắt bỏ. Bức tranh sẽ thiếu đi điều gì?", [
    ("Một đường nối từ trên xuống dưới", "Không có dải khăn, gương mặt và bờ tường sẽ như hai phần tách rời.", None),
    ("Một mảng xanh cân với màu đỏ", "Dải khăn xanh nằm cạnh áo đỏ, bỏ đi thì màu đỏ sẽ lấn át.", None),
    ("Không thiếu gì nhiều", "Với bạn, dải khăn chỉ là một chi tiết phụ.", None),
    ("Khó hình dung", "Khó hình dung cũng cho thấy chi tiết ấy đã quen mắt.", None),
 ], fb="Thử bỏ đi một chi tiết là cách để thấy nó làm gì trong bức tranh.", d=b("BRANCH_3C")),
 "Q2B.2_CD": Q("Bạn thử nhìn chiếc áo đỏ và viền lông nâu ở cổ áo. Bạn có cảm giác như sờ được chất liệu không?", [
    ("Có, trông rất thật", "Lớp lông ở cổ và nếp vải của áo được vẽ đủ kỹ để gợi cảm giác chạm.", None),
    ("Một chút", "Một chút cũng đủ cho thấy họa sĩ để ý tới chất liệu.", None),
    ("Không lắm", "Áo đỏ được vẽ đơn giản hơn gương mặt khá nhiều, nên cảm giác ấy có thể mờ hơn.", None),
 ], fb="Cảm giác chạm được vào chất liệu là điều nhiều bức tranh xưa cố gắng tạo ra.", d=q("Q2B.3_CD")),
 "Q2B.3_CD": Q("Màu đỏ của áo nằm cạnh màu xanh lục của khăn, trên một nền gần như đen. Hai màu ấy cùng tạo cảm giác gì?", [
    ("Sang trọng", "Hai màu đậm, trầm trên nền tối đúng là gợi vẻ sang trọng.", None),
    ("Ấm áp", "Màu đỏ làm phần thân ông ấm lên giữa khoảng tối.", None),
    ("Nổi bật, rực rỡ", "Đỏ và xanh lục đặt cạnh nhau làm nhau nổi lên.", None),
    ("Hơi đối chọi", "Hai màu tương phản mạnh có thể gây cảm giác đối chọi.", None),
 ], fb="Cách hai màu đứng cạnh nhau thay đổi cả cảm giác của bức tranh.", d=q("Q2B.4_CD")),
 "Q2B.4_CD": Q("Người ta thường đoán địa vị một người qua cách họ ăn mặc. Bạn nghĩ trang phục này cho biết gì về ông?", [
    ("Một người khá giả", "Len, lông và màu nhuộm đậm thường là đồ của người có điều kiện.", None),
    ("Một người làm việc có vị trí", "Trang phục chỉn chu mà không phô trương hợp với một người có chức phận.", None),
    ("Một người bình thường", "Không có trang sức hay chi tiết lộng lẫy nên ông có thể chỉ là người bình thường.", None),
    ("Không đoán được", "Không đoán được cũng hợp lý, trang phục chỉ là một manh mối.", None),
 ], fb="Trang phục là một manh mối, nhưng không bao giờ là toàn bộ câu chuyện.", d=b("BRANCH_3A"),
    conditional_next=[{"condition": "Người dùng muốn biết thời đại, địa vị, lịch sử của trang phục", "next": b("BRANCH_3D")}],
    **trig("Người dùng hỏi về trang phục, địa vị, thời đại", "C9")),
}

b2c = {
 "Q2C.1": Q("Mình cùng nhìn xuống góc dưới bên trái nhé, nơi có một bàn tay cầm cuộn giấy nhỏ. Điều gì ở đó khiến bạn tò mò nhất?", [
    ("Cách bàn tay nắm cuộn giấy", "Cách một người cầm đồ vật đôi khi nói lên tâm trạng của họ.", q("Q2C.2_A")),
    ("Cuộn giấy trong tay ông", "Cuộn giấy nhỏ màu kem là vật duy nhất ông cầm trong tranh.", q("Q2C.2_BC")),
    ("Những nét chữ trên cuộn giấy", "Mặt ngoài cuộn giấy có vài nét chữ, một chi tiết rất dễ bị bỏ qua.", q("Q2C.2_BC")),
    ("Bàn tay đặt sát bờ tường", "Bàn tay nằm ngay trên mép đá, như sắp chạm vào bờ tường.", q("Q2C.2_D")),
 ], fb="Đồ vật trong tay nhân vật thường là một manh mối."),
 "Q2C.2_A": Q("Bạn thử nhìn các ngón tay đang ôm lấy cuộn giấy. Ông cầm nó như thế nào?", [
    ("Nắm chặt", "Các ngón tay khép quanh cuộn giấy có thể gợi vẻ giữ chặt.", None),
    ("Cầm hờ", "Cuộn giấy nằm khá nhẹ trong tay, như sắp đặt xuống.", None),
    ("Như đang định đưa cho ai", "Cuộn giấy chìa ra ở mép tranh, như đang hướng về phía người xem.", None),
    ("Khó nói", "Bàn tay vẽ khá đơn giản nên khó đọc cử chỉ cũng là bình thường.", None),
 ], fb="Một cử chỉ nhỏ của bàn tay có thể đổi cả câu chuyện của bức tranh.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Bạn thử so bàn tay với gương mặt nhé. Bàn tay được vẽ kỹ như gương mặt hay đơn giản hơn?", [
    ("Gương mặt kỹ hơn hẳn", "Gương mặt có từng nếp nhăn, còn bàn tay được vẽ đơn giản hơn nhiều.", None),
    ("Gần như nhau", "Với bạn, cả hai đều thật như nhau.", None),
    ("Mình không để ý trước đó", "Giờ để ý rồi, bạn sẽ thấy mắt mình luôn bị kéo về gương mặt.", None),
 ], fb="Chỗ nào được vẽ kỹ hơn thường là chỗ họa sĩ muốn mình nhìn lâu hơn.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu ông buông cuộn giấy ra, để bàn tay trống không, bạn nghĩ bức chân dung sẽ kể về ông ít đi hay nhiều hơn?", [
    ("Ít đi, cuộn giấy là một manh mối", "Không có cuộn giấy, mình sẽ mất một gợi ý về con người ông.", None),
    ("Nhiều hơn, mình sẽ nhìn gương mặt kỹ hơn", "Bớt một vật, mắt mình sẽ dồn hết vào gương mặt.", None),
    ("Không khác mấy", "Với bạn, gương mặt đã kể đủ về ông.", None),
 ], fb="Thử bỏ đi một vật là cách để thấy vật ấy quan trọng thế nào.", d=b("BRANCH_3B")),
 "Q2C.2_BC": Q("Bạn thử nhìn kỹ cuộn giấy: màu kem, cuộn tròn, có vài nét chữ ở mặt ngoài. Bạn đoán đó là gì?", [
    ("Một lá thư", "Một lá thư cuộn lại là đoán rất hợp, như một lời nhắn chưa mở.", None),
    ("Giấy tờ công việc", "Giấy tờ cuộn tròn là thứ người làm việc giấy tờ hay mang theo.", None),
    ("Một bài thơ hay bản nhạc", "Một bài thơ, một bản nhạc cũng có thể được cuộn lại như vậy.", None),
    ("Không đoán được", "Không đoán được cũng hợp lý: chính bảo tàng giữ tranh cũng chưa biết chắc.", None),
 ], fb="Đoán xem vật trong tay là gì là cách mình bắt đầu đoán người cầm nó là ai.", d=q("Q2C.3_BC"),
    **trig("Người dùng hỏi cuộn giấy là gì, ông cầm gì", "C10")),
 "Q2C.3_BC": Q("Những nét chữ lại nằm ở mặt ngoài cuộn giấy, nơi ai cũng có thể thấy. Bạn nghĩ vì sao họa sĩ để người xem thấy những nét chữ ấy?", [
    ("Để người xem tò mò", "Vài nét chữ đọc không ra là cách rất hay để giữ người xem lại.", None),
    ("Như một manh mối về danh tính", "Có thể lắm, chữ trên giấy tờ thường là tên hay chức phận.", None),
    ("Chỉ là chi tiết cho giống thật", "Cũng có thể đó chỉ là cách họa sĩ làm cuộn giấy trông thật hơn.", None),
    ("Mình chưa biết", "Chưa biết là câu trả lời rất thật với chi tiết này.", None),
 ], fb="Một chi tiết lạ thường là chỗ đáng dừng lại.", d=q("Q2C.4_BC")),
 "Q2C.4_BC": Q("Một vật nhỏ trong tay đôi khi gợi ra nghề nghiệp của người cầm nó. Bạn nghĩ cuộn giấy gợi ông làm công việc gì?", [
    ("Làm giấy tờ, sổ sách", "Một người làm giấy tờ cầm cuộn giấy là hình ảnh rất tự nhiên.", None),
    ("Viết thư, giao thiệp", "Người hay viết thư, đưa tin cũng hay cầm giấy cuộn.", None),
    ("Sáng tác thơ hay nhạc", "Một người sáng tác cũng có thể được vẽ với trang giấy của mình.", None),
    ("Không gợi được gì", "Không gợi được gì cũng là một cách nhìn: có khi cuộn giấy chỉ là cuộn giấy.", None),
 ], fb="Mỗi cách đoán nghề nghiệp mở ra một câu chuyện khác về người đàn ông.", d=b("BRANCH_3A"),
    conditional_next=[{"condition": "Người dùng muốn biết người đàn ông thật sự là ai, làm nghề gì", "next": b("BRANCH_3D")}],
    **trig("Người dùng hỏi người đàn ông là ai, làm nghề gì", "C1", "C10")),
 "Q2C.2_D": Q("Bàn tay đặt ngay trên mép bờ tường, như sắp chạm vào đá. Vị trí ấy tạo cho bạn cảm giác gì?", [
    ("Ông đang tựa vào bờ tường", "Bàn tay sát mép đá làm bờ tường trông như một chỗ tựa thật.", None),
    ("Ông như đứng sau một quầy hay một bậc cửa", "Bờ tường đá đúng là giống một bậc cửa sổ hay một mặt quầy.", None),
    ("Ông như ở rất gần mình", "Bàn tay chạm gần mép tranh làm ông như bước ra gần người xem.", None),
    ("Không có cảm giác gì đặc biệt", "Với bạn, bàn tay chỉ là một chi tiết nhỏ.", None),
 ], fb="Vị trí của bàn tay cho biết nhân vật đứng ở đâu so với mình.", d=q("Q2C.3_D")),
 "Q2C.3_D": Q("Bàn tay và cuộn giấy nằm ngay trên những dòng chữ khắc trên đá. Bạn có muốn nhìn tiếp bờ tường ấy không?", [
    ("Có", "Mình cùng nhìn xuống bờ tường đá nhé.", b("BRANCH_2D")),
    ("Mình muốn đi tiếp", "Được, mình cùng nghĩ về mối quan hệ giữa bạn và người đàn ông nhé.", b("BRANCH_3B")),
 ], fb="Các chi tiết trong tranh thường dẫn sang nhau."),
}

b2d = {
 "Q2D.1": Q("Mình cùng nhìn xuống dải đá xám chạy ngang phần dưới bức tranh nhé. Ở bờ tường này, điều gì bạn thấy trước tiên?", [
    ("Dòng chữ lớn trên bờ tường", "Dòng chữ lớn là thứ nổi bật nhất trên bờ tường.", q("Q2D.2_A")),
    ("Hai dòng chữ nhỏ trên và dưới", "Hai dòng chữ nhỏ rất dễ bị bỏ qua, bạn để ý được là tinh mắt.", q("Q2D.2_B")),
    ("Vết nứt và những chỗ sứt mẻ", "Vết nứt chạy chéo qua đá là một chi tiết rất đáng nhìn.", q("Q2D.2_C")),
    ("Việc đá chắn ngang trước người đàn ông", "Bờ tường đúng là nằm giữa ông và người xem.", q("Q2D.2_D")),
 ], fb="Bờ tường đá chiếm cả phần dưới bức tranh, một phần nhiều người lướt qua quá nhanh."),
 "Q2D.2_A": Q("Bạn thử đọc chậm từng chữ của dòng lớn: L-E-A-L S-O-U-V-E-N-I-R. Những con chữ ấy trông như được khắc vào đá hay viết lên đá?", [
    ("Như khắc sâu vào đá", "Mép chữ có chỗ sáng chỗ tối nên trông như có độ sâu thật.", None),
    ("Như viết bằng sơn lên đá", "Nhìn kỹ, các nét chữ cũng có thể giống nét vẽ.", None),
    ("Mình không phân biệt được", "Không phân biệt được là đúng điều họa sĩ muốn đạt tới.", None),
 ], fb="Đọc chậm từng chữ là cách nhìn mà ít người kiên nhẫn làm.", d=q("Q2D.3_A"),
    **trig("Người dùng nhắc tới chữ trông như khắc thật, như thật, kỹ thuật", "C6")),
 "Q2D.3_A": Q("Bạn thử phóng to dòng chữ và nhìn vào mép các nét, nơi ánh sáng và bóng gặp nhau. Điều gì khiến chữ trông có chiều sâu?", [
    ("Bóng tối bên trong nét chữ", "Một vệt tối trong lòng nét là thứ khiến chữ như lõm vào đá.", None),
    ("Mép chữ sáng hơn", "Viền sáng ở mép nét như ánh sáng đang chạm vào cạnh đá.", None),
    ("Màu đá xung quanh", "Mặt đá lốm đốm xung quanh làm các nét chữ trông như nằm trong đá.", None),
    ("Mình không chắc", "Không chắc cũng không sao, chỉ cần biết mình đang bị mắt đánh lừa một chút.", None),
 ], fb="Một chút sáng, một chút tối đủ để biến mặt phẳng thành chiều sâu.", d=q("Q2D.4_A"),
    **trig("Người dùng nhắc tới kỹ thuật vẽ chữ, đánh lừa thị giác", "C6")),
 "Q2D.4_A": Q("Dòng chữ này lớn hơn hẳn mọi thứ khác trên bờ tường. Bạn nghĩ nó giống điều gì nhất?", [
    ("Một lời nhắn", "Một dòng chữ lớn ngay trước mặt người xem đúng là giống một lời nhắn.", None),
    ("Một cái tên", "Chữ lớn khắc trên đá thường là tên người, tên nơi chốn.", None),
    ("Một lời đề tặng", "Một lời đề tặng thường được đặt ở chỗ trang trọng nhất, như ở đây.", None),
    ("Một câu khắc trên bia đá", "Chữ khắc trên đá rất dễ gợi tới bia đá.", None),
 ], fb="Mỗi cách hiểu cho dòng chữ là một cách đọc khác cho cả bức tranh.", d=b("BRANCH_3C"),
    conditional_next=[{"condition": "Người dùng hỏi dòng chữ nghĩa là gì, viết gì", "next": b("BRANCH_3D")}],
    **trig("Người dùng hỏi dòng chữ nghĩa là gì", "C3")),
 "Q2D.2_B": Q("Bạn thử tìm hai dòng chữ nhỏ: một dòng ở trên chữ lớn, một dòng sát mép dưới. Hai dòng ấy có gì khác với dòng chữ lớn?", [
    ("Chữ nhỏ và mảnh hơn", "Chữ nhỏ, nét mảnh nên phải nhìn rất gần mới thấy.", None),
    ("Kiểu chữ lạ, khó đọc", "Dòng phía trên dùng những chữ cái trông khá lạ, nhiều người không đọc được.", None),
    ("Như được cào nhẹ lên đá", "Hai dòng nhỏ trông nông hơn, như vết cào hơn là vết đục.", None),
    ("Mình chưa nhìn ra", "Hai dòng này rất nhỏ, bạn thử phóng to bờ tường lên nhé.", None),
 ], fb="Phân biệt các dòng chữ là bước đầu để hiểu bờ tường đang nói gì.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ba dòng chữ có ba cỡ khác nhau. Nếu phải đoán, bạn nghĩ dòng nào chứa điều quan trọng nhất?", [
    ("Dòng lớn ở giữa", "Chữ lớn nhất, đặt giữa nhất thường là điều người ta muốn nói rõ nhất.", None),
    ("Dòng nhỏ phía trên", "Một dòng nhỏ, khó đọc có thể là điều chỉ người trong cuộc mới hiểu.", None),
    ("Dòng dưới cùng", "Dòng dưới cùng thường là chỗ ghi tên người làm ra tác phẩm.", None),
    ("Cả ba như nhau", "Có khi ba dòng phải đọc cùng nhau mới thành một ý.", None),
 ], fb="Kích thước chữ cũng là một cách họa sĩ sắp đặt điều gì nói to, điều gì nói nhỏ.", d=q("Q2D.4_B")),
 "Q2D.4_B": Q("Những dòng chữ khiến bức chân dung như đang nói với người xem. Bạn có muốn biết ba dòng chữ ấy viết gì không?", [
    ("Có, mình muốn biết", "Mình cùng tìm hiểu ba dòng chữ nhé.", b("BRANCH_3D")),
    ("Để sau, mình muốn nhìn tiếp bờ tường", "Được, mình cùng nhìn những vết nứt trên đá nhé.", q("Q2D.2_C")),
 ], fb="Muốn biết thêm hay muốn nhìn thêm đều là cách đi tiếp tốt."),
 "Q2D.2_C": Q("Bạn thử tìm vết nứt chạy chéo qua đá và những chỗ mép đá bị sứt. Những dấu vết ấy gợi cho bạn cảm giác gì?", [
    ("Cũ kỹ, lâu đời", "Vết nứt và mép sứt làm bờ tường như đã đứng đó rất lâu.", None),
    ("Mong manh", "Một bờ đá nứt có thể gợi cảm giác thứ gì đó đang vỡ dần.", None),
    ("Như một tấm bia ngoài trời", "Đá nứt, chữ khắc rất dễ gợi tới một tấm bia đã qua mưa nắng.", None),
    ("Trước đó mình không để ý", "Vết nứt khá mảnh, nhiều người không thấy ở lần nhìn đầu.", None),
 ], fb="Những dấu vết của thời gian thường làm bức tranh có thêm một lớp nghĩa.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Họa sĩ hoàn toàn có thể vẽ một bờ tường lành lặn. Bạn nghĩ vì sao ông chọn vẽ đá có vết nứt?", [
    ("Để trông thật hơn", "Đá thật hiếm khi phẳng lì, vết nứt làm bờ tường đáng tin hơn.", None),
    ("Để gợi thời gian trôi qua", "Vết nứt là dấu vết của năm tháng, rất hợp với một dòng chữ như lời nhắn.", None),
    ("Để gợi một sự mất mát", "Một thứ bền như đá mà cũng nứt có thể gợi sự mất mát.", None),
    ("Mình chưa nghĩ ra", "Câu hỏi này không có đáp án sẵn, mình cứ giữ nó lại nhé.", None),
 ], fb="Một chi tiết được cố ý vẽ ra thường mang theo một ý.", d=b("BRANCH_3C"),
    **trig("Người dùng nhắc tới cái chết, tưởng niệm, bia mộ", "C5")),
 "Q2D.2_D": Q("Bờ tường nằm ngang ngay trước người đàn ông, giữa ông và người xem. Đứng trước bức tranh, bạn thấy bờ tường ấy giống như gì?", [
    ("Một bậc cửa sổ", "Giống như ông đang đứng sau một khung cửa nhìn ra.", None),
    ("Một chiếc bàn", "Giống như ông đang đứng sau một chiếc bàn làm việc.", None),
    ("Một tấm bia", "Đá có chữ khắc đúng là gợi hình một tấm bia.", None),
    ("Một ranh giới", "Bờ tường như một đường ranh mà mình không bước qua được.", None),
 ], fb="Bờ tường quyết định khá nhiều khoảng cách giữa mình và người trong tranh.", d=q("Q2D.3_D")),
 "Q2D.3_D": Q("Mình thử tưởng tượng bỏ bờ tường đi, để người đàn ông đứng trên nền tối. Bạn cảm thấy ông gần mình hơn hay xa mình hơn?", [
    ("Gần hơn", "Không còn gì chắn ngang, ông sẽ như đứng ngay trước mặt mình.", None),
    ("Xa hơn", "Không có bờ tường để định vị, ông có thể trôi vào khoảng tối phía sau.", None),
    ("Không khác mấy", "Với bạn, gương mặt mới là thứ quyết định khoảng cách.", None),
    ("Khó hình dung", "Bờ tường gắn với bức tranh tới mức khó tưởng tượng thiếu nó.", None),
 ], fb="Thử bỏ đi một phần lớn của tranh giúp thấy phần ấy làm được gì.", d=b("BRANCH_3C")),
}

b2e = {
 "Q2E.1": Q("Mình thử lùi lại một bước và nhìn cách mọi thứ được sắp xếp trong khung tranh nhé. Bạn cảm thấy bố cục bức tranh thế nào?", [
    ("Chật, người chiếm gần hết khung", "Khung tranh hẹp và người đàn ông lấp gần kín, nên cảm giác khá chật.", None),
    ("Cân đối, vững vàng", "Bờ tường nằm ngang phía dưới như một cái nền đỡ cả hình người.", None),
    ("Hơi lệch về một bên", "Ông xoay người và nhìn sang trái, nên bức tranh có một hướng nghiêng nhẹ.", None),
    ("Đơn giản, tập trung", "Không có đồ đạc hay phong cảnh, mọi thứ dồn vào một con người.", None),
 ], fb="Cách sắp xếp khung tranh ảnh hưởng tới cảm giác trước khi mình kịp nhận ra.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại vài mảng màu trên nền tối. Mảng màu nào kéo mắt bạn trước tiên?", [
    ("Đỏ của chiếc áo", "Màu đỏ là mảng màu ấm và lớn nhất, rất dễ kéo mắt.", None),
    ("Xanh lục của chiếc khăn", "Khối xanh lục ôm lấy phần đầu, ngay trên gương mặt.", None),
    ("Xám của bờ tường", "Dải xám ngang phía dưới là mảng màu sáng và phẳng nhất.", None),
    ("Màu da sáng của gương mặt", "Gương mặt sáng nhất tranh nên thường là chỗ mắt dừng lại đầu tiên.", None),
 ], fb="Nheo mắt nhìn là một cách để thấy bộ khung màu của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
    ("Gương mặt", "Gương mặt đúng là nơi được chiếu sáng rõ nhất.", q("Q2E.3_A")),
    ("Bàn tay và cuộn giấy", "Bàn tay và cuộn giấy màu kem cũng bắt sáng khá rõ.", q("Q2E.3_B")),
    ("Bờ tường đá", "Bờ tường xám sáng hơn hẳn nền tối phía trên.", q("Q2E.3_C")),
    ("Không chắc", "Không chắc cũng không sao, mình thử nhìn gần nhé.", q("Q2E.3_D")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước."),
 "Q2E.3_A": Q("Ánh sáng chiếu từ bên trái và rơi lên gương mặt ông. Ánh sáng ấy khiến gương mặt trông như thế nào?", [
    ("Rõ từng đường nét", "Ánh sáng nghiêng làm từng nếp da, gò má hiện lên rõ.", None),
    ("Mềm mại", "Chuyển tiếp từ sáng sang tối trên má khá êm, nên gương mặt trông mềm.", None),
    ("Nghiêm hơn", "Một bên sáng, một bên tối có thể làm vẻ mặt nghiêm lại.", None),
    ("Già dặn hơn", "Ánh sáng làm rõ nếp nhăn nên ông có thể trông già dặn hơn.", None),
 ], fb="Ánh sáng là cách họa sĩ nặn khối cho gương mặt.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Cuộn giấy màu kem và bàn tay cũng bắt sáng, ngay dưới gương mặt. Bạn có thấy mắt mình đi từ gương mặt xuống bàn tay không?", [
    ("Có", "Hai vùng sáng nối nhau làm mắt mình đi theo một đường từ trên xuống.", None),
    ("Không, mắt mình dừng ở gương mặt", "Với bạn, gương mặt giữ mắt mình lại mạnh hơn.", None),
 ], fb="Những vùng sáng thường nối với nhau thành một con đường cho mắt.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bờ tường đá sáng hơn nền nhưng tối hơn gương mặt. Theo bạn, ánh sáng trên bờ tường làm dòng chữ nổi lên hay chìm xuống?", [
    ("Nổi lên", "Ánh sáng nhẹ trên đá làm những nét chữ lõm vào hiện rõ hơn.", None),
    ("Chìm xuống", "Có chỗ chữ nhỏ như hòa vào màu đá.", None),
    ("Vừa đủ để đọc", "Đủ sáng để đọc mà không lấn át gương mặt, một sự cân bằng khéo.", None),
 ], fb="Ánh sáng trên bờ tường được tính sao cho không tranh chỗ với gương mặt.", d=q("Q2E.4")),
 "Q2E.3_D": Q("Nhìn gần đôi khi giúp mình thấy ánh sáng theo cách khác. Bạn thử phóng to gương mặt rồi tìm điểm sáng nhất. Điểm ấy ở đâu?", [
    ("Trán và gò má", "Trán và gò má hứng ánh sáng từ bên trái rõ nhất.", None),
    ("Đôi mắt", "Điểm sáng nhỏ trong lòng mắt là chi tiết rất tinh.", None),
    ("Sống mũi", "Sống mũi bắt một vệt sáng mảnh, làm gương mặt có khối.", None),
    ("Vẫn khó nói", "Ánh sáng ở đây khá đều, nên khó chỉ ra một điểm cũng là bình thường.", None),
 ], fb="Nhìn gần giúp mình thấy những điểm sáng mà nhìn xa bỏ qua.", d=q("Q2E.4")),
 "Q2E.4": Q("Nền phía sau gần như đen hoàn toàn, không có căn phòng hay phong cảnh nào. Nền tối ấy khiến bạn cảm thấy thế nào về người đàn ông?", [
    ("Ông nổi bật hẳn lên", "Không có gì phía sau, mọi sự chú ý dồn hết vào ông.", None),
    ("Ông như đứng một mình", "Khoảng tối trống trải có thể khiến ông trông đơn độc.", None),
    ("Bức tranh yên tĩnh hơn", "Một nền không có chi tiết thừa làm bức tranh lặng hẳn đi.", None),
    ("Hơi lạnh lẽo", "Nền tối dày có thể gợi một chút lạnh lẽo.", None),
 ], fb="Phần nền trống cũng là một lựa chọn của họa sĩ, không phải chỗ bị bỏ quên.", d=b("BRANCH_3C")),
}

cross = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bạn đã nhìn cả gương mặt lẫn chiếc khăn và trang phục. Bạn nghĩ trang phục có làm gương mặt ông trông khác đi không?",
   "Mình thử tưởng tượng ông bỏ chiếc khăn xuống. Gương mặt ấy có còn giữ được vẻ trầm lặng như bây giờ không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Bạn đã nhìn gương mặt và bàn tay cầm cuộn giấy. Bạn nghĩ ánh mắt và cuộn giấy có cùng kể một câu chuyện không?",
   "Nếu ông đang nhìn về phía người sẽ nhận cuộn giấy, bạn nghĩ người đó là ai?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Bạn đã nhìn gương mặt và những dòng chữ trên bờ tường. Bạn nghĩ gương mặt và dòng chữ có cùng một tâm trạng không?",
   "Mình thử tưởng tượng bờ tường không có chữ nào. Gương mặt ông khi ấy có bớt bí ẩn đi không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Dải khăn buông xuống gần chạm tới bờ tường có chữ. Bạn nghĩ đó là tình cờ hay một cách nối hai phần với nhau?",
   "Nếu dải khăn được vén lên, bạn nghĩ mối liên hệ giữa người đàn ông và bờ tường có yếu đi không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Cả cuộn giấy lẫn bờ tường đều có chữ. Bạn nghĩ hai nơi có chữ ấy liên quan gì đến nhau?",
   "Nếu những nét chữ trên cuộn giấy là một cái tên, bạn có nghĩ nó liên quan tới dòng chữ trên đá không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Bạn đã nhìn gương mặt và cách ánh sáng chiếu lên nó. Ánh sáng có làm thay đổi cảm xúc bạn đọc được trên gương mặt không?",
   "Nếu ánh sáng chiếu từ bên phải thay vì bên trái, bạn nghĩ gương mặt ông sẽ trông khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Bạn đã nhìn bờ tường đá và nền tối phía trên. Hai phần ấy cùng tạo nên một không khí như thế nào?",
   "Nếu nền phía sau là một khung cửa sáng, bạn nghĩ bờ tường đá còn gợi cảm giác như một tấm bia không?"]},
]

# =============================================================================== STAGE 3
b3a = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại với nhau nhé. Dựa trên đó, bạn nghĩ người đàn ông đang ở trong trạng thái nào?", [
    ("Trầm tư", "Ánh mắt nhìn xa và đôi môi khép lại đúng là dáng của người đang nghĩ.", q("Q3A.2_A")),
    ("Bình thản", "Không một nét căng nào trên gương mặt, nên vẻ bình thản có chỗ dựa.", q("Q3A.2_B")),
    ("Buồn, có điều canh cánh", "Đôi mắt ươn ướt và bờ tường nứt vỡ có thể cùng gợi một nỗi buồn.", q("Q3A.2_C")),
    ("Kín đáo, giữ điều gì cho riêng mình", "Một người không nhìn mình, môi mím lại, rất dễ gợi cảm giác đang giữ kín.", q("Q3A.2_D")),
    ("Nhiều cảm xúc cùng lúc", "Gương mặt này đúng là không dễ gói vào một cảm xúc.", q("Q3A.2_E")),
    ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Mình cùng nghĩ về sự trầm tư một chút nhé. Theo bạn, ông có thể đang nghĩ về điều gì?", [
    ("Công việc đang dang dở", "Cuộn giấy trong tay có thể gợi một việc còn chưa xong.", None),
    ("Một người thân", "Ánh mắt nhìn đi nơi khác có thể đang hướng về một người.", None),
    ("Chính cuộc đời mình", "Một gương mặt từng trải như vậy rất hợp với lúc nghĩ về đời mình.", None),
    ("Một điều đã qua", "Bờ tường cũ và ánh mắt xa xăm cùng gợi về những gì đã qua.", None),
 ], fb="Đoán điều nhân vật đang nghĩ là cách mình đặt mình vào vị trí của họ.", d=q("Q3A.3_A")),
 "Q3A.3_A": Q("Bạn thử nhìn lại gương mặt với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn tin ông đang nghĩ ngợi?", [
    ("Ánh mắt nhìn xa", "Một ánh mắt không dừng ở đâu là dấu hiệu rõ nhất của suy nghĩ.", None),
    ("Đôi môi mím", "Môi mím lại như người đang cân nhắc điều gì đó.", None),
    ("Vẻ mặt không biểu lộ", "Khi không biểu lộ gì ra ngoài, người ta thường đang hướng vào trong.", None),
    ("Cả dáng người đứng yên", "Một dáng người tĩnh lặng hoàn toàn cũng gợi sự suy tư.", None),
 ], fb="Tìm lại chi tiết trên tranh giúp cảm nhận của bạn có chỗ dựa.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bình thản trên một gương mặt có thể đến từ nhiều nguồn. Bạn nghĩ sự bình thản của ông đến từ đâu?", [
    ("Một cuộc sống ổn định", "Trang phục chỉn chu có thể gợi một cuộc sống ổn định.", None),
    ("Tính cách điềm đạm", "Có những người vốn điềm đạm, và gương mặt ấy hợp với kiểu người này.", None),
    ("Ông đang đứng yên để được vẽ", "Đứng mẫu cho họa sĩ lâu cũng làm gương mặt người ta lắng xuống.", None),
    ("Mình không chắc", "Không chắc cũng không sao, sự bình thản đôi khi không cần lý do.", None),
 ], fb="Bình thản là một cảm xúc khó vẽ, vì nó gần như không có dấu hiệu nào.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Mình thử đặt hai cảm xúc cạnh nhau nhé. Theo bạn, sự bình thản và sự lạnh lùng có dễ bị nhầm với nhau không?", [
    ("Có, rất dễ", "Một gương mặt không biểu lộ có thể được đọc theo cả hai cách.", None),
    ("Không, chúng khác hẳn", "Với bạn, bình thản có hơi ấm mà lạnh lùng thì không.", None),
    ("Tùy người nhìn", "Cảm xúc mình đọc được trên tranh luôn có một phần là của chính mình.", None),
 ], fb="Phân biệt các cảm xúc gần nhau là cách nhìn gương mặt tinh hơn.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Có những nỗi buồn không hiện ra thành nước mắt. Bạn nghĩ điều gì có thể khiến ông canh cánh?", [
    ("Một mất mát", "Dòng chữ như lời nhắn trên đá có thể gợi về một mất mát.", None),
    ("Một trách nhiệm nặng nề", "Cuộn giấy trong tay có thể là một trách nhiệm ông đang mang.", None),
    ("Tuổi tác", "Những nếp nhăn được vẽ kỹ có thể gợi nỗi lo về tuổi già.", None),
    ("Mình không đoán được", "Một nỗi buồn không rõ lý do cũng là một nỗi buồn thật.", None),
 ], fb="Đoán nguồn gốc của một nỗi buồn là cách mình đồng cảm với nhân vật.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
    ("Đôi mắt ươn ướt", "Ánh ướt trong mắt đúng là chi tiết gần nhất với một nỗi buồn.", q("Q3A.4")),
    ("Bờ tường nứt vỡ", "Đá nứt có thể là cách họa sĩ nói về sự mất mát, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
    ("Nền tối phía sau", "Khoảng tối bao quanh làm nỗi buồn như lan ra cả bức tranh.", q("Q3A.4")),
    ("Dòng chữ trên đá", "Một dòng chữ lớn như lời nhắn có thể mang theo nỗi nhớ, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Hãy thử tưởng tượng điều ông đang giữ lại cho riêng mình. Bạn nghĩ đó có thể là gì?", [
    ("Một bí mật trong công việc", "Cuộn giấy có chữ có thể là chỗ cất bí mật ấy.", None),
    ("Một tình cảm", "Một tình cảm không nói ra hợp với đôi môi khép chặt.", None),
    ("Một nỗi lo", "Nỗi lo giấu kín thường làm ánh mắt trôi đi nơi khác.", None),
    ("Không có gì cả", "Có thể ông chỉ là người kín đáo, và mình đang tưởng tượng thêm.", None),
 ], fb="Tưởng tượng điều nhân vật giữ kín là một trong những niềm vui khi xem chân dung.", d=q("Q3A.3_D")),
 "Q3A.3_D": Q("Cảm giác ai đó đang giữ kín điều gì thường đến từ một chi tiết rất nhỏ. Với bạn, chi tiết ấy nằm ở đâu?", [
    ("Cuộn giấy có chữ", "Vài nét chữ không đọc được trên cuộn giấy đúng là rất giống một điều giữ kín.", None),
    ("Đôi môi khép chặt", "Đôi môi mím lại là hình ảnh quen thuộc của người không nói ra.", None),
    ("Ánh mắt không nhìn mình", "Không nhìn vào mắt người đối diện cũng là một cách giữ khoảng cách.", None),
    ("Dòng chữ khó đọc trên đá", "Dòng chữ bằng những chữ cái lạ như một lời chỉ dành cho người hiểu.", None),
 ], fb="Bạn đã tìm được chỗ bức tranh 'giữ bí mật' của nó.", d=b("BRANCH_3E")),
 "Q3A.2_E": Q("Một gương mặt có thể mang nhiều cảm xúc cùng lúc, như những lớp màu chồng lên nhau. Bạn nghĩ đó là những cảm xúc nào?", [
    ("Bình thản và buồn", "Hai cảm xúc này có thể cùng nằm trên một gương mặt lặng im.", None),
    ("Nghiêm nghị và hiền lành", "Vẻ nghiêm ở đôi môi và nét hiền ở đôi mắt có thể cùng tồn tại.", None),
    ("Tự tin và mệt mỏi", "Dáng đứng thẳng mà ánh mắt mỏi có thể gợi hai cảm xúc này.", None),
    ("Mình chưa gọi tên được", "Chưa gọi tên được cũng là thấy gương mặt này có nhiều lớp.", None),
 ], fb="Nhận ra nhiều lớp cảm xúc là một cách nhìn gương mặt rất tinh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
    ("Nhìn lại gương mặt thêm lần nữa", "Mình cùng quay lại gương mặt nhé.", b("BRANCH_2A")),
    ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
    ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
    ("Liên hệ với bản thân mình", "Mình cùng nghĩ về bạn và người trong tranh nhé.", b("BRANCH_3B")),
    ("Ý nghĩa của bờ tường và nền tối", "Mình cùng nghĩ về bờ tường và nền tối nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại một khoảnh khắc, cũng có thể giữ lại cả một con người. Theo bạn, bức tranh này đang giữ lại điều gì?", [
    ("Một khoảnh khắc bình thường", "Một lúc ông đứng yên, nghĩ ngợi, như mọi ngày khác.", None),
    ("Dáng vẻ của ông lúc đó", "Một bức chân dung như tấm ảnh giữ lại dung mạo của một người.", None),
    ("Ký ức về ông", "Dòng chữ như lời nhắn trên đá khiến bức tranh rất giống một kỷ niệm.", None),
    ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức chân dung giữ lại thường là điều người đặt vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng nhắc tới ký ức, tưởng nhớ, người đã mất", "C5")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn gương mặt này, bạn nghĩ họ có thấy giống bạn không?", [
    ("Có lẽ giống", "Có những cảm xúc trên gương mặt này khá rõ để nhiều người cùng thấy.", None),
    ("Có lẽ khác", "Một gương mặt khó đoán sẽ được mỗi người đọc một kiểu.", None),
    ("Mỗi người sẽ thấy một kiểu", "Đó cũng là điều khiến xem tranh cùng người khác thú vị.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Bạn vừa nghĩ đến cả cách người khác nhìn bức tranh. Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn theo một hướng khác?", [
    ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
    ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

b3b = {
 "Q3B.1": Q("Mình thử nghĩ về chính bạn, người đang đứng trước bức chân dung này nhé. Khi ông không nhìn bạn, bạn cảm thấy mối quan hệ giữa hai người thế nào?", [
    ("Mình như người lạ đi ngang qua", "Một người không nhìn mình đúng là dễ khiến mình thấy như khách qua đường.", q("Q3B.2_A")),
    ("Mình như người được ông nhờ ghi nhớ", "Dòng chữ lớn ngay trước mặt người xem có thể khiến mình thấy như được nhờ nhớ.", q("Q3B.2_B")),
    ("Có một khoảng cách khó vượt qua", "Bờ tường và ánh mắt nhìn đi nơi khác cùng tạo ra khoảng cách ấy.", q("Q3B.2_C")),
    ("Không cảm thấy mối quan hệ cụ thể", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức chân dung đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Như thể bạn đang lặng lẽ quan sát một người không biết mình ở đó. Bạn có muốn biết ông đang nghĩ gì không?", [
    ("Có, rất muốn", "Sự tò mò ấy chính là sợi dây giữa bạn và người trong tranh.", None),
    ("Không, mình thích để vậy", "Để một người giữ suy nghĩ của riêng họ cũng là một cách tôn trọng.", None),
    ("Mình đoán được phần nào", "Những gì bạn đã quan sát đủ để đoán một phần.", None),
 ], fb="Tò mò hay không, mình vẫn đang có một mối liên hệ với ông.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bức tranh là một lời nhờ ghi nhớ, bạn sẽ nhớ điều gì về người đàn ông này?", [
    ("Ánh mắt của ông", "Ánh mắt nhìn xa là thứ dễ ở lại trong đầu nhất.", None),
    ("Vẻ ngoài bình dị", "Nhớ một người qua vẻ bình dị của họ cũng là một cách nhớ rất thật.", None),
    ("Cuộn giấy trong tay", "Cuộn giấy là một chi tiết nhỏ mà rất riêng của ông.", None),
    ("Dòng chữ trên đá", "Dòng chữ lớn chính là thứ bức tranh muốn người xem nhớ.", None),
 ], fb="Điều mình chọn để nhớ nói lên nhiều về chính mình.", d=q("Q3B.3_B")),
 "Q3B.3_B": Q("Mình hỏi một câu riêng hơn nhé: nếu được vẽ một bức chân dung để người khác nhớ tới, bạn muốn có dòng chữ nào bên dưới?",
    fb="Mình ghi lại dòng chữ của bạn. Đó cũng là một cách để thấy bức tranh này gần với mình hơn.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bạn thử gọi tên khoảng cách ấy nhé. Theo bạn, khoảng cách giữa mình và ông đến từ đâu?", [
    ("Bờ tường chắn phía trước", "Bờ tường đá đúng là nằm ngang giữa ông và mình.", None),
    ("Ánh mắt nhìn đi chỗ khác", "Một ánh mắt không gặp mắt mình là khoảng cách rõ nhất.", None),
    ("Gần sáu trăm năm thời gian", "Bức tranh được vẽ năm 1432, gần sáu thế kỷ trước, đó cũng là một khoảng cách lớn.", None),
    ("Nền tối quanh ông", "Khoảng tối như tách ông ra khỏi thế giới của mình.", None),
 ], fb="Gọi tên được khoảng cách là bước đầu để thấy cách nó được tạo ra.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng ông có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
    ("Đừng quên tôi", "Câu ấy rất hợp với dòng chữ lớn trên bờ tường.", None),
    ("Hãy đọc cuộn giấy này", "Cuộn giấy chìa ra ở mép tranh như đang chờ được đọc.", None),
    ("Tôi chỉ là một người bình thường", "Vẻ ngoài bình dị của ông rất hợp với câu ấy.", None),
    ("Mình không đoán được", "Một người kín đáo như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng ông quay lại nhìn thẳng vào bạn. Khi đó, mối quan hệ giữa hai người thay đổi thế nào?", [
    ("Gần gũi hơn", "Một ánh nhìn thẳng có thể xóa đi phần lớn khoảng cách.", None),
    ("Khó xử hơn", "Bị nhìn thẳng bởi một người lạ có khi khiến mình lúng túng.", None),
    ("Như đang trò chuyện", "Khi hai ánh mắt gặp nhau, bức tranh như thành một cuộc nói chuyện.", None),
    ("Không thay đổi", "Với bạn, khoảng cách ấy không nằm ở ánh mắt.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

b3c = {
 "Q3C.1": Q("Người đàn ông ở phía sau, bờ tường đá ở phía trước, xung quanh là nền tối. Bạn nghĩ bờ tường và nền tối có vai trò gì?", [
    ("Chỉ để làm nổi người đàn ông", "Nền tối và bờ tường đơn giản đúng là làm ông nổi hẳn lên.", q("Q3C.2_A")),
    ("Tạo một ranh giới giữa ông và người xem", "Bờ tường như một đường ranh, ông ở bên kia, mình ở bên này.", q("Q3C.2_B")),
    ("Biến bức tranh thành một nơi để tưởng nhớ", "Đá có chữ khắc, có vết nứt, rất dễ gợi một nơi tưởng nhớ.", q("Q3C.2_C")),
 ], fb="Những gì quanh nhân vật thường kể phần câu chuyện mà nhân vật không nói."),
 "Q3C.2_A": Q("Hãy tưởng tượng phía sau ông là một căn phòng đầy đồ đạc. Bức chân dung sẽ khác đi thế nào?", [
    ("Kể được nhiều hơn về ông", "Đồ đạc quanh một người thường cho biết nghề nghiệp, gia cảnh.", None),
    ("Mất đi sự tập trung", "Nhiều thứ hơn thì gương mặt sẽ bớt nổi bật.", None),
    ("Bớt bí ẩn", "Biết ông ở đâu, làm gì, phần khó đoán sẽ mỏng đi.", None),
    ("Không khác mấy", "Với bạn, gương mặt vẫn sẽ là trung tâm.", None),
 ], fb="Thử thêm vào một thứ là cách để thấy sự trống trải hiện tại có ý nghĩa gì.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Một ranh giới vừa ngăn cách vừa giữ khoảng cách an toàn. Bạn nghĩ bờ tường đang giữ khoảng cách cho ai: người đàn ông hay người xem?", [
    ("Người đàn ông", "Bờ tường như che chắn cho ông, giữ ông trong thế giới riêng.", None),
    ("Người xem", "Bờ tường cũng giữ mình đứng ở bên ngoài, đủ xa để nhìn.", None),
    ("Cả hai", "Một ranh giới thường có tác dụng cho cả hai phía.", None),
    ("Không ai cả", "Với bạn, bờ tường chỉ là một chỗ để khắc chữ.", None),
 ], fb="Ranh giới trong tranh thường là ranh giới giữa hai thế giới.", d=q("Q3C.6")),
 "Q3C.2_C": Q("Nếu bức tranh là một nơi để tưởng nhớ, bạn nghĩ bờ tường đá nứt vỡ gợi điều gì?", [
    ("Thời gian trôi qua", "Vết nứt trên đá là dấu vết của năm tháng.", None),
    ("Sự mong manh của đời người", "Đá cũng nứt được, huống chi một đời người.", None),
    ("Ký ức vẫn còn dù đá đã mòn", "Dòng chữ vẫn rõ dù đá đã nứt, như ký ức vẫn ở lại.", None),
    ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để câu hỏi này mở.", None),
 ], fb="Một chi tiết vật chất như vết nứt có thể mang một ý nghĩa rất lớn.", d=q("Q3C.3"),
    **trig("Người dùng nhắc tới cái chết, tưởng niệm, bia mộ", "C5")),
 "Q3C.3": Q("Bạn thử nhìn lại dòng chữ lớn trên đá với cảm giác ấy trong đầu. Dòng chữ gợi cho bạn liên tưởng gì?",
    fb="Mình ghi lại liên tưởng của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6"),
    **trig("Người dùng hỏi dòng chữ nghĩa là gì", "C3")),
 "Q3C.6": Q("Bạn đã nhìn người đàn ông cùng với bờ tường và nền tối quanh ông. Khi nghĩ về mối liên hệ giữa chúng, cảm nhận của bạn về bức tranh có thay đổi không?", [
    ("Bức tranh trở nên buồn hơn", "Bờ tường và nền tối có thể khiến cả bức tranh trầm xuống.", b("BRANCH_3E")),
    ("Bức tranh nhiều ý nghĩa hơn", "Khi các phần nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
    ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
    ("Mình muốn nhìn lại bờ tường", "Mình cùng quay lại bờ tường đá nhé.", b("BRANCH_2D")),
 ], fb="Nhìn nhân vật cùng không gian quanh họ thường làm bức tranh trọn vẹn hơn."),
}

b3d = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
    ("Người đàn ông trong tranh là ai?", "", q("Q3D.2_A"), {"context": ["C1", "C10"]}),
    ("Ba dòng chữ trên bờ tường viết gì?", "", q("Q3D.2_B"), {"context": ["C3", "C4"]}),
    ("Vì sao bức tranh được vẽ?", "", q("Q3D.2_C"), {"context": ["C5"]}),
    ("Ai đã vẽ bức tranh này?", "", q("Q3D.2_D"), {"context": ["C2"]}),
    ("Chữ trên đá được vẽ thế nào mà trông như khắc?", "", q("Q3D.2_E"), {"context": ["C6"]}),
    ("Vì sao bức tranh này quan trọng?", "", q("Q3D.2_F"), {"context": ["C7", "C11"]}),
    ("Ông mặc trang phục gì?", "", q("Q3D.2_G"), {"context": ["C9"]}),
    ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Khi biết người ta chỉ có thể đoán ông là ai, bạn nhìn gương mặt ấy có khác đi không?", [
    ("Có, ông bí ẩn hơn", "Một người có thật mà không ai biết tên đúng là bí ẩn hơn.", S4),
    ("Có, mình muốn tự đoán nghề của ông", "Cuộn giấy và trang phục là những manh mối để bạn tự đoán.", S4),
    ("Không, cảm nhận vẫn như trước", "Gương mặt tự nó đã đủ nói, dù không biết tên.", S4),
    ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Không biết tên đôi khi làm mình nhìn một người kỹ hơn."),
 "Q3D.2_B": Q("Biết dòng chữ lớn nghĩa là 'Kỷ niệm trung thành', bạn nhìn lại bờ tường thấy thế nào?", [
    ("Như một lời đề tặng", "Dòng chữ như được viết cho một người, hay về một người.", S4),
    ("Như một lời từ biệt", "Một kỷ niệm khắc trên đá cũng có thể là lời chào cuối.", S4),
    ("Không khác trước", "Cảm nhận của bạn về bờ tường đã rõ từ trước khi biết nghĩa.", S4),
    ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Biết nghĩa của chữ thường làm cả bức tranh đổi nghĩa theo."),
 "Q3D.2_C": Q("Có giả thuyết bức tranh được vẽ để tưởng nhớ ông sau khi ông mất. Nếu đúng vậy, chi tiết nào trong tranh có ý nghĩa mới với bạn?", [
    ("Bờ tường nứt vỡ", "Bờ tường nứt khi ấy giống một tấm bia đã qua năm tháng.", S4),
    ("Ánh mắt nhìn xa", "Ánh mắt nhìn ra ngoài khung tranh có thể đọc như nhìn về một nơi khác.", S4),
    ("Nền tối", "Nền tối có thể mang thêm vẻ tĩnh lặng của sự tưởng nhớ.", S4),
    ("Mình muốn nhìn lại bờ tường", "Mình cùng quay lại bờ tường đá nhé.", b("BRANCH_2D")),
 ], fb="Một giả thuyết có thể làm mình nhìn lại cả những chi tiết đã quen."),
 "Q3D.2_D": Q("Một họa sĩ của triều đình lại vẽ một người có vẻ ngoài rất bình thường. Điều đó khiến bạn nghĩ gì về người đàn ông?", [
    ("Ông hẳn có vị trí quan trọng", "Được họa sĩ triều đình vẽ thường là dấu hiệu của một vị trí đáng kể.", S4),
    ("Ông là người được quý trọng", "Có thể ông được ai đó rất quý mến nên mới được vẽ lại.", S4),
    ("Mình muốn biết ông là ai", "Mình cùng xem những giả thuyết về ông nhé.", q("Q3D.1")),
    ("Không nghĩ gì đặc biệt", "Với bạn, gương mặt quan trọng hơn câu chuyện phía sau.", S4),
 ], fb="Biết ai vẽ đôi khi giúp mình đoán người được vẽ là ai."),
 "Q3D.2_E": Q("Đọc về một kỹ thuật là một chuyện, tự mình nhìn thấy nó lại là chuyện khác. Bạn có muốn quay lại bờ tường để tìm dấu vết của kỹ thuật ấy không?", [
    ("Có", "Mình cùng quay lại bờ tường đá nhé.", b("BRANCH_2D")),
    ("Không, mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
    ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Thấy tận mắt một kỹ thuật làm mình nhớ nó lâu hơn."),
 "Q3D.2_F": Q("Mình muốn nghe suy nghĩ của riêng bạn. Theo bạn, một bức chân dung vẽ một người bình thường có thể quan trọng vì điều gì?", [
    ("Vì nó chân thật", "Sự chân thật là điều nhiều người tìm thấy ở bức tranh này.", None),
    ("Vì nó giữ lại một con người có thật", "Giữ lại một người thật qua gần sáu thế kỷ là điều không nhỏ.", None),
    ("Vì cách vẽ tài tình", "Những dòng chữ như khắc thật và đôi mắt ánh ướt đúng là tài tình.", None),
    ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều làm một bức tranh quan trọng với bạn có thể khác với sách vở.", d=q("Q3D.3_F")),
 "Q3D.3_F": Q("Mình thử hỏi rộng hơn một chút nhé. Theo bạn, một bức tranh có cần nổi tiếng thì mới đáng để nhìn chậm không?", [
    ("Có", "Với bạn, sự nổi tiếng là một lý do tốt để dừng lại.", None),
    ("Không", "Với bạn, bức tranh nào cũng có thể đáng nhìn chậm.", None),
    ("Tùy người xem", "Mỗi người có một lý do riêng để dừng lại trước một bức tranh.", None),
 ], fb="Câu hỏi này không có đáp án đúng, chỉ có cách nghĩ của bạn.", d=S4),
 "Q3D.2_G": Q("Bạn thử nhìn lại chiếc khăn và chiếc áo với thông tin vừa đọc nhé. Trang phục ấy có giúp bạn hình dung rõ hơn về thời của ông không?", [
    ("Có", "Trang phục là một cửa sổ nhỏ nhìn vào một thời đại.", S4),
    ("Không", "Với bạn, trang phục vẫn chỉ là một phần của bức tranh.", S4),
    ("Mình muốn nhìn lại trang phục", "Mình cùng quay lại chiếc khăn và chiếc áo nhé.", b("BRANCH_2B")),
 ], fb="Biết thêm về trang phục giúp mình nhìn nó bằng con mắt khác."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
    fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

b3e = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
    ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
    ("Không, mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
    ("Mình muốn kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một chi tiết khác. Bạn muốn thử nhìn lại bức tranh từ chi tiết nào?", [
    ("Từ dòng chữ thay vì gương mặt", "Bắt đầu từ chữ, bức tranh có thể giống một tấm bia hơn là một chân dung.", None),
    ("Từ cuộn giấy", "Bắt đầu từ cuộn giấy, ông có thể trở thành một người của công việc.", None),
    ("Từ vết nứt trên đá", "Bắt đầu từ vết nứt, bức tranh có thể nói về thời gian.", None),
    ("Từ nền tối", "Bắt đầu từ nền tối, ông có thể trông cô độc hơn.", None),
 ], fb="Đổi điểm bắt đầu thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh theo một cách mới. Khi nhìn như vậy, cảm nhận của bạn về người đàn ông có thay đổi không?", [
    ("Có, khác hẳn", "Một điểm bắt đầu khác đã cho bạn một bức tranh khác.", None),
    ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
    ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
    ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
    ("Cảm xúc của riêng mình", "Cảm xúc riêng cũng là một nguồn hiểu tranh rất thật.", None),
    ("Thông tin mình đã đọc", "Thông tin giúp mình nhìn rõ hơn những gì có trên tranh.", None),
    ("Kết hợp tất cả", "Kết hợp nhiều nguồn thường cho một cách hiểu vững nhất.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
    ("Có", "Mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
    ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này.", S4),
    ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

# =============================================================================== STAGE 4 (khuôn Mona Lisa)
st4 = copy.deepcopy(REF["ML"]["stages"]["STAGE_4"])
q43b = st4["questions"]["Q4.3_B"]
q43b["options"] = [
    {"id": "A", "label": "Gương mặt và ánh mắt", "feedback": "Gương mặt là nơi giữ chân người xem lâu nhất, và với bạn cũng vậy."},
    {"id": "B", "label": "Chiếc khăn và trang phục", "feedback": "Chiếc khăn xanh và áo đỏ đã ở lại trong đầu bạn, một lựa chọn khá riêng."},
    {"id": "C", "label": "Bàn tay và cuộn giấy", "feedback": "Cuộn giấy nhỏ là chi tiết nhiều người bỏ qua, mà bạn lại nhớ."},
    {"id": "D", "label": "Bờ tường đá và dòng chữ", "feedback": "Dòng chữ trên đá như một lời nhắn, và nó đã đến được với bạn."},
    {"id": "E", "label": "Bố cục và ánh sáng", "feedback": "Bạn nhớ cách bức tranh được dựng lên, như cách nhìn của người họa sĩ."},
]
q43e = st4["questions"]["Q4.3_E"]
q43e["options"] = [
    {"id": "A", "label": "Gương mặt", "next": b("BRANCH_2A"), "feedback": "Mình cùng quay lại gương mặt nhé."},
    {"id": "B", "label": "Chiếc khăn và trang phục", "next": b("BRANCH_2B"), "feedback": "Mình cùng quay lại chiếc khăn và trang phục nhé."},
    {"id": "C", "label": "Bàn tay và cuộn giấy", "next": b("BRANCH_2C"), "feedback": "Mình cùng quay lại bàn tay và cuộn giấy nhé."},
    {"id": "D", "label": "Bờ tường đá và dòng chữ", "next": b("BRANCH_2D"), "feedback": "Mình cùng quay lại bờ tường đá nhé."},
    {"id": "E", "label": "Bố cục và ánh sáng", "next": b("BRANCH_2E"), "feedback": "Mình cùng nhìn lại bố cục và ánh sáng nhé."},
    {"id": "F", "label": "Một chủ đề lịch sử", "next": b("BRANCH_3D"), "feedback": "Mình cùng tìm hiểu câu chuyện phía sau bức tranh nhé."},
]
q43e["max_options_exception"] = True

# =============================================================================== ghép
brief = json.loads((ROOT / "content/paintings/leal-souvenir/brief.json").read_text(encoding="utf-8"))
painting = json.loads((ROOT / "content/paintings/leal-souvenir/painting.json").read_text(encoding="utf-8"))


def br(title, qs, entry, extra=None):
    d = {"title": title, "entry_question": entry, "questions": qs}
    d.update(extra or {})
    return d


blocks = {
    "STAGE_1": {"id": "STAGE_1", "name": "FIRST IMPRESSION", "goal": "Ấn tượng đầu, 1 chi tiết liên quan đến ấn tượng đầu",
                "questions": s1},
    "BRANCH_2A": br("Gương mặt và ánh mắt", b2a, "Q2A.1"),
    "BRANCH_2B": br("Khăn đội đầu và trang phục", b2b, "Q2B.1"),
    "BRANCH_2C": br("Bàn tay và cuộn giấy", b2c, "Q2C.1"),
    "BRANCH_2D": br("Bờ tường đá và dòng chữ", b2d, "Q2D.1"),
    "BRANCH_2E": br("Bố cục, màu sắc và ánh sáng", b2e, "Q2E.1", {"entry_rules": [
        {"condition": "Người dùng vào nhánh từ lựa chọn 'màu sắc/ánh sáng' (entry_hint = color_light) hoặc chọn màu sắc/ánh sáng ở bất kỳ câu hỏi nào",
         "start_at": "Q2E.3"},
        {"condition": "Các trường hợp còn lại", "start_at": "Q2E.1"}]}),
    "cross": [{**g, "input_type": "free_text_or_options",
               "next_after_answer": {"type": "dynamic", "rule": "return_current_branch"}} for g in cross],
    "BRANCH_3A": br("Phân tích cảm xúc", b3a, "Q3A.1"),
    "BRANCH_3B": br("Liên hệ bản thân", b3b, "Q3B.1"),
    "BRANCH_3C": br("Ý nghĩa của bờ tường và nền tối", b3c, "Q3C.1"),
    "BRANCH_3D": br("Kiến thức hội họa và bối cảnh lịch sử", b3d, "Q3D.1"),
    "BRANCH_3E": br("Tìm hiểu, cân nhắc góc nhìn khác", b3e, "Q3E.1"),
    "STAGE_4": st4,
}
script = ms.assemble("leal-souvenir", painting, brief, blocks, REF)
script["meta"]["generated_by"] = "Claude, viết tay theo luồng Mona_Lisa / Landscape_with_St_Jerome"
out = ROOT / "content/paintings/leal-souvenir/script.json"
out.write_text(json.dumps(script, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("đã ghi", out)
