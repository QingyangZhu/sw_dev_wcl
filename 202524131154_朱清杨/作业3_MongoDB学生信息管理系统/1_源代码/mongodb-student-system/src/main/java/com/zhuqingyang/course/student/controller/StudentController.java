package com.zhuqingyang.course.student.controller;

import com.zhuqingyang.course.student.model.Student;
import com.zhuqingyang.course.student.service.StudentService;
import jakarta.validation.Valid;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

@Controller
public class StudentController {
    private final StudentService service;

    public StudentController(StudentService service) {
        this.service = service;
    }

    @GetMapping("/")
    public String index(@RequestParam(required = false) String keyword, Model model) {
        model.addAttribute("students", service.search(keyword));
        model.addAttribute("keyword", keyword == null ? "" : keyword);
        model.addAttribute("total", service.search(null).size());
        return "students";
    }

    @GetMapping("/students/new")
    public String createForm(Model model) {
        model.addAttribute("student", new Student());
        model.addAttribute("mode", "create");
        return "student-form";
    }

    @PostMapping("/students")
    public String create(@Valid @ModelAttribute Student student, BindingResult bindingResult,
                         Model model, RedirectAttributes redirectAttributes) {
        if (bindingResult.hasErrors()) {
            model.addAttribute("mode", "create");
            return "student-form";
        }
        try {
            service.create(student);
            redirectAttributes.addFlashAttribute("message", "学生信息新增成功");
            return "redirect:/";
        } catch (IllegalArgumentException ex) {
            bindingResult.rejectValue("studentNo", "duplicate", ex.getMessage());
            model.addAttribute("mode", "create");
            return "student-form";
        }
    }

    @GetMapping("/students/{id}/edit")
    public String editForm(@PathVariable String id, Model model) {
        model.addAttribute("student", service.get(id));
        model.addAttribute("mode", "edit");
        return "student-form";
    }

    @PostMapping("/students/{id}")
    public String update(@PathVariable String id, @Valid @ModelAttribute Student student,
                         BindingResult bindingResult, Model model, RedirectAttributes redirectAttributes) {
        if (bindingResult.hasErrors()) {
            model.addAttribute("mode", "edit");
            return "student-form";
        }
        try {
            service.update(id, student);
            redirectAttributes.addFlashAttribute("message", "学生信息修改成功");
            return "redirect:/";
        } catch (IllegalArgumentException ex) {
            bindingResult.rejectValue("studentNo", "duplicate", ex.getMessage());
            model.addAttribute("mode", "edit");
            return "student-form";
        }
    }

    @PostMapping("/students/{id}/delete")
    public String delete(@PathVariable String id, RedirectAttributes redirectAttributes) {
        service.delete(id);
        redirectAttributes.addFlashAttribute("message", "学生信息删除成功");
        return "redirect:/";
    }
}
