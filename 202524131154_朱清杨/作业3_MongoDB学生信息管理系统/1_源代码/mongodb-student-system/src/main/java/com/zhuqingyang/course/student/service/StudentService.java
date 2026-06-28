package com.zhuqingyang.course.student.service;

import com.zhuqingyang.course.student.model.Student;
import com.zhuqingyang.course.student.repository.StudentRepository;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.util.List;

@Service
public class StudentService {
    private final StudentRepository repository;

    public StudentService(StudentRepository repository) {
        this.repository = repository;
    }

    public List<Student> search(String keyword) {
        if (!StringUtils.hasText(keyword)) {
            return repository.findAll()
                    .stream()
                    .sorted((a, b) -> a.getStudentNo().compareToIgnoreCase(b.getStudentNo()))
                    .toList();
        }
        String normalized = keyword.trim();
        return repository.findByNameContainingIgnoreCaseOrStudentNoContainingIgnoreCaseOrResearchDirectionContainingIgnoreCase(
                normalized, normalized, normalized
        );
    }

    public Student get(String id) {
        return repository.findById(id).orElseThrow(() -> new IllegalArgumentException("学生不存在"));
    }

    public Student create(Student student) {
        if (repository.existsByStudentNo(student.getStudentNo())) {
            throw new IllegalArgumentException("学号已存在");
        }
        return repository.save(student);
    }

    public Student update(String id, Student form) {
        Student student = get(id);
        repository.findByStudentNo(form.getStudentNo())
                .filter(existing -> !existing.getId().equals(id))
                .ifPresent(existing -> {
                    throw new IllegalArgumentException("学号已存在");
                });
        student.setStudentNo(form.getStudentNo());
        student.setName(form.getName());
        student.setClassName(form.getClassName());
        student.setResearchDirection(form.getResearchDirection());
        student.setCredits(form.getCredits());
        student.setEmail(form.getEmail());
        student.setPhone(form.getPhone());
        student.setAdvisor(form.getAdvisor());
        student.setProject(form.getProject());
        student.setJoinedAt(form.getJoinedAt());
        student.setStatus(form.getStatus());
        return repository.save(student);
    }

    public void delete(String id) {
        repository.deleteById(id);
    }
}
